"""
Irradiated Insight Demodulator CLI — offline, SIMULATED.
Examples:
  python -m irradiated_insight.cli --text "INSIGHT" --modulation QPSK
  python -m irradiated_insight.cli --word CAPSULECRAFT
  python -m irradiated_insight.cli --bcode B-9.0.m3.T1
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .backbone import parse_bcode, radiating_circuit, word_transmission
from .demodulator import MODULATIONS, demodulate_frame, symbols_to_text, text_to_symbols


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="irradiated_insight.cli",
        description="SIMULATED demodulator on the backbone circuitry generator",
    )
    parser.add_argument("--text", help="Text to modulate, send through the simulated channel, and demodulate")
    parser.add_argument("--modulation", choices=MODULATIONS, default="QPSK")
    parser.add_argument("--snr-db", type=float, default=30.0)
    parser.add_argument("--seed", type=int, default=4179)
    parser.add_argument("--word", help="Word to emit as continuous alphabet-tower B-code transmission")
    parser.add_argument("--bcode", help="Parse and inspect one B-code, e.g. B-9.0.m3.T1")
    parser.add_argument("--digit", type=int, help="Inspect the radiating circuit for one digit -9..+9")
    parser.add_argument("--level", type=int, default=0, help="Base stack level m")
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    try:
        if args.bcode:
            print(json.dumps(parse_bcode(args.bcode).to_dict(), indent=2))
            return 0
        if args.word:
            print(json.dumps(word_transmission(args.word, base_level=args.level), indent=2))
            return 0
        if args.digit is not None:
            print(json.dumps(radiating_circuit(args.digit, level=args.level), indent=2))
            return 0
        text = args.text or "INSIGHT"
        symbols = text_to_symbols(text, args.modulation)
        frame = demodulate_frame(
            symbols, modulation=args.modulation, snr_db=args.snr_db,
            seed=args.seed, base_level=args.level,
        )
        frame["input_text"] = text
        frame["recovered_text"] = symbols_to_text(frame["recovered_symbols"], args.modulation)
        print(json.dumps(frame, indent=2))
        return 0
    except ValueError as exc:
        print(f"[REFUSED] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
