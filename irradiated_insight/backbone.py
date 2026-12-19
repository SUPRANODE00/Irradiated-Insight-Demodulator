"""
Backbone Circuitry Generator — simplified continuity module.

Two signed rows, -9..0 and 0..+9, sharing the ZERO-ADAPTIVE 0 where
the fold crosses -d -> 0 -> +d. Each digit stacks above itself at
level m = 0, 1, 2, ... without bound (unbounded addressing, finite
render window), so every digit is an infinite tower with a tunnel
running vertically through its centre connecting all levels. Every
cell carries the supplemental binary bit: 0 on the negative side,
1 on the positive, 0/1 at zero. B-codes address any cell in any
stack, e.g. B-9.0.m3.T1 (digit -9, bit 0, level 3, tunnel 1).
Alphabet: A=1..Z=26, each letter owning a 1-9 digital-root tower;
words become continuous B-code transmission.

Model accounting only: "infinite" means unbounded addressing with a
finite render window. No infinite-energy claim. SIMULATED.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

DIGITS = list(range(-9, 10))  # -9..0 and 0..+9 share the ZERO-ADAPTIVE 0
_BCODE_RE = re.compile(r"^B([+-]?\d+)\.([01](?:/1)?)\.m(\d+)\.T(\d+)$")


def supplemental_bit(digit: int) -> str:
    if digit < 0:
        return "0"
    if digit > 0:
        return "1"
    return "0/1"


def digital_root(n: int) -> int:
    n = abs(int(n))
    while n > 9:
        n = sum(int(ch) for ch in str(n))
    return n


@dataclass(frozen=True)
class BackboneCell:
    digit: int
    bit: str
    level: int  # m, unbounded
    tunnel: int = 1
    phase: float = 0.0

    @property
    def bcode(self) -> str:
        sign = f"+{self.digit}" if self.digit > 0 else str(self.digit)
        return f"B{sign}.{self.bit}.m{self.level}.T{self.tunnel}"

    def to_dict(self) -> Dict[str, Any]:
        return {**asdict(self), "bcode": self.bcode, "data_state": "SIMULATED"}


def cell(digit: int, level: int = 0, tunnel: int = 1, phase: float = 0.0) -> BackboneCell:
    if digit not in DIGITS:
        raise ValueError(f"digit must be in -9..+9, got {digit}")
    if level < 0:
        raise ValueError("stack level m cannot be negative")
    if tunnel < 1:
        raise ValueError("tunnel index starts at 1")
    return BackboneCell(
        digit=digit,
        bit=supplemental_bit(digit),
        level=level,
        tunnel=tunnel,
        phase=round(phase % 360.0, 4),
    )


def parse_bcode(code: str) -> BackboneCell:
    match = _BCODE_RE.match(code.strip())
    if not match:
        raise ValueError(f"Invalid B-code: {code!r} (expected e.g. B-9.0.m3.T1)")
    digit = int(match.group(1))
    parsed = cell(digit, level=int(match.group(3)), tunnel=int(match.group(4)))
    if match.group(2) != parsed.bit:
        raise ValueError(
            f"B-code bit {match.group(2)!r} does not match digit {digit} "
            f"(expected {parsed.bit!r})"
        )
    return parsed


def fold(digit: int) -> List[int]:
    """The fold crossing: -d -> 0 (ZERO-ADAPTIVE) -> +d."""
    if digit not in DIGITS:
        raise ValueError(f"digit must be in -9..+9, got {digit}")
    if digit == 0:
        return [0]
    return [-abs(digit), 0, abs(digit)]


def stack_window(base_level: int = 0, levels: int = 4) -> List[List[Dict[str, Any]]]:
    """Finite render window into the unbounded towers."""
    if base_level < 0 or levels < 1:
        raise ValueError("base_level >= 0 and levels >= 1 required")
    return [
        [cell(d, level=base_level + offset).to_dict() for d in DIGITS]
        for offset in range(levels)
    ]


def letter_tower(letter: str, level: int = 0) -> Dict[str, Any]:
    letter = letter.upper()
    if len(letter) != 1 or not letter.isalpha():
        raise ValueError(f"Expected a single A-Z letter, got {letter!r}")
    value = ord(letter) - ord("A") + 1  # A=1..Z=26
    root = digital_root(value)
    return {
        "letter": letter,
        "value": value,
        "digital_root": root,
        "cell": cell(root, level=level).to_dict(),
        "data_state": "SIMULATED",
    }


def word_transmission(word: str, base_level: int = 0) -> Dict[str, Any]:
    """Continuous B-code transmission: each letter rises one stack level."""
    letters = [ch for ch in word.upper() if ch.isalpha()]
    if not letters:
        raise ValueError("Word must contain at least one A-Z letter")
    towers = [letter_tower(ch, level=base_level + i) for i, ch in enumerate(letters)]
    return {
        "word": "".join(letters),
        "towers": towers,
        "bcode_stream": " ".join(t["cell"]["bcode"] for t in towers),
        "data_state": "SIMULATED",
    }


def radiating_circuit(digit: int, level: int = 0, phase: float = 0.0) -> Dict[str, Any]:
    """Row bus + tunnel + fold for one tower cell, phase per tick."""
    c = cell(digit, level=level, phase=phase)
    return {
        "cell": c.to_dict(),
        "row_bus": "negative" if digit < 0 else ("positive" if digit > 0 else "zero-adaptive"),
        "tunnel": f"T{c.tunnel} through digit {digit} tower, levels 0..unbounded",
        "fold": fold(digit),
        "variables": {
            "d": digit,
            "b": c.bit,
            "m": level,
            "T": c.tunnel,
            "phi_deg": c.phase,
        },
        "data_state": "SIMULATED",
    }
