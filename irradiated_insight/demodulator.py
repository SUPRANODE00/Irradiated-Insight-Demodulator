"""
Irradiated Insight Demodulator — SIMULATED signal demodulation whose
recovered symbols land directly on the backbone circuitry generator.

Synthetic AM / FM / BPSK / QPSK / 16-QAM symbol streams are generated
and demodulated in pure Python (no hardware, no network, no live RF).
Each recovered symbol maps to a signed backbone digit -9..+9 with its
supplemental binary bit, rising one stack level m per symbol, so a
demodulated frame reads as a continuous B-code transmission through
the digit towers. "Irradiated insight" is the symbolic frame: insight
radiating through the backbone circuit. Model accounting only.
"""

from __future__ import annotations

import cmath
import hashlib
import json
import math
import random
from typing import Any, Dict, List, Sequence

from .backbone import cell, digital_root

MODULATIONS = ("AM", "FM", "BPSK", "QPSK", "QAM16")
_BITS_PER_SYMBOL = {"AM": 4, "FM": 4, "BPSK": 1, "QPSK": 2, "QAM16": 4}


def _constellation(modulation: str) -> List[complex]:
    if modulation == "BPSK":
        return [complex(-1, 0), complex(1, 0)]
    if modulation == "QPSK":
        return [cmath.exp(1j * math.radians(a)) for a in (45, 135, 225, 315)]
    if modulation == "QAM16":
        levels = (-3, -1, 1, 3)
        return [complex(i, q) / math.sqrt(10) for q in levels for i in levels]
    # AM/FM: 16-level amplitude/frequency ladder on the real axis.
    return [complex(-0.9 + 0.12 * i, 0) for i in range(16)]


def modulate(symbols: Sequence[int], modulation: str, snr_db: float = 30.0,
             seed: int = 4179) -> List[complex]:
    """Synthetic channel: constellation points plus seeded Gaussian noise."""
    if modulation not in MODULATIONS:
        raise ValueError(f"modulation must be one of {MODULATIONS}")
    points = _constellation(modulation)
    rng = random.Random(seed)
    sigma = 10 ** (-snr_db / 20.0) / math.sqrt(2)
    received = []
    for symbol in symbols:
        if not 0 <= symbol < len(points):
            raise ValueError(f"symbol {symbol} out of range for {modulation}")
        noise = complex(rng.gauss(0, sigma), rng.gauss(0, sigma))
        received.append(points[symbol] + noise)
    return received


def demodulate(received: Sequence[complex], modulation: str) -> List[int]:
    """Nearest-constellation-point decision for each received sample."""
    if modulation not in MODULATIONS:
        raise ValueError(f"modulation must be one of {MODULATIONS}")
    points = _constellation(modulation)
    return [
        min(range(len(points)), key=lambda i: abs(sample - points[i]))
        for sample in received
    ]


def symbol_to_digit(symbol: int, modulation: str) -> int:
    """Map a recovered symbol onto the signed backbone row -9..+9."""
    count = len(_constellation(modulation))
    if not 0 <= symbol < count:
        raise ValueError(f"symbol {symbol} out of range for {modulation}")
    if count == 1:
        return 0
    # Linear spread across -9..+9, rounded to the nearest tower digit.
    return round(-9 + 18 * symbol / (count - 1))


def demodulate_frame(
    symbols: Sequence[int],
    modulation: str = "QPSK",
    snr_db: float = 30.0,
    seed: int = 4179,
    base_level: int = 0,
) -> Dict[str, Any]:
    """Full simulated pass: modulate -> channel -> demodulate -> backbone."""
    received = modulate(symbols, modulation, snr_db=snr_db, seed=seed)
    recovered = demodulate(received, modulation)
    errors = sum(1 for a, b in zip(symbols, recovered) if a != b)
    cells = [
        cell(symbol_to_digit(symbol, modulation), level=base_level + i).to_dict()
        for i, symbol in enumerate(recovered)
    ]
    frame = {
        "modulation": modulation,
        "snr_db": snr_db,
        "bits_per_symbol": _BITS_PER_SYMBOL[modulation],
        "transmitted_symbols": list(symbols),
        "recovered_symbols": recovered,
        "symbol_errors": errors,
        "symbol_error_rate": round(errors / len(symbols), 6) if symbols else 0.0,
        "backbone_cells": cells,
        "bcode_stream": " ".join(c["bcode"] for c in cells),
        "digital_root_checksum": digital_root(
            sum(recovered) + len(recovered)
        ) if recovered else 0,
        "data_state": "SIMULATED",
        "live_rf": "UNAVAILABLE",
    }
    canonical = json.dumps(frame, sort_keys=True, separators=(",", ":"))
    frame["sha256_digest"] = hashlib.sha256(canonical.encode()).hexdigest()
    return frame


def text_to_symbols(text: str, modulation: str) -> List[int]:
    """Encode text bytes into constellation symbols (MSB-first)."""
    if modulation not in MODULATIONS:
        raise ValueError(f"modulation must be one of {MODULATIONS}")
    bits = _BITS_PER_SYMBOL[modulation]
    symbols: List[int] = []
    for byte in text.encode("utf-8"):
        for shift in range(8 - bits, -1, -bits):
            symbols.append((byte >> shift) & ((1 << bits) - 1))
    return symbols


def symbols_to_text(symbols: Sequence[int], modulation: str) -> str:
    bits = _BITS_PER_SYMBOL[modulation]
    out = bytearray()
    acc = 0
    filled = 0
    for symbol in symbols:
        acc = (acc << bits) | symbol
        filled += bits
        if filled >= 8:
            filled -= 8
            out.append((acc >> filled) & 0xFF)
    return bytes(out).decode("utf-8", errors="replace")
