"""D3M13N CAPSULECRAFT — Irradiated Insight Demodulator (SIMULATED)."""

from .backbone import (
    BackboneCell,
    cell,
    digital_root,
    fold,
    letter_tower,
    parse_bcode,
    radiating_circuit,
    stack_window,
    supplemental_bit,
    word_transmission,
)
from .demodulator import (
    MODULATIONS,
    demodulate,
    demodulate_frame,
    modulate,
    symbol_to_digit,
    symbols_to_text,
    text_to_symbols,
)

__version__ = "0.1.0"
__all__ = [
    "BackboneCell", "MODULATIONS", "cell", "demodulate", "demodulate_frame",
    "digital_root", "fold", "letter_tower", "modulate", "parse_bcode",
    "radiating_circuit", "stack_window", "supplemental_bit", "symbol_to_digit",
    "symbols_to_text", "text_to_symbols", "word_transmission",
]
