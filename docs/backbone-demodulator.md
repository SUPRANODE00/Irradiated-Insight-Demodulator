# Backbone × Demodulator — design notes

**SIMULATED.** Model accounting only; no live RF, no infinite-energy claim.

## Backbone circuitry generator (simplified)

- Rows: −9…0 and 0…+9, sharing the ZERO-ADAPTIVE 0 (one zero, not two).
- Fold: `−d → 0 → +d` for every digit d.
- Towers: each digit stacks at level m = 0, 1, 2, … without bound;
  a tunnel (T1) runs vertically through the tower centre connecting levels.
- Supplemental binary: bit 0 for d<0, bit 1 for d>0, bit 0/1 at d=0.
- B-code: `B<digit>.<bit>.m<level>.T<tunnel>`, e.g. `B-9.0.m3.T1`,
  `B+9.1.m0.T1`, `B0.0/1.m2.T1`.
- Alphabet: A=1…Z=26; digital root gives each letter a 1–9 tower;
  a word rises one level per letter as continuous transmission.
- Radiating circuit: row bus (negative / zero-adaptive / positive) +
  tunnel + fold, phase φ advancing per tick.
- Rendering is always a finite window into unbounded addressing.

## Demodulator mapping

| Modulation | Bits/symbol | Constellation | Symbol→digit |
|---|---|---|---|
| BPSK | 1 | ±1 | 0→−9, 1→+9 |
| QPSK | 2 | 45°/135°/225°/315° | −9, −3, +3, +9 |
| AM | 4 | 16-level amplitude ladder | linear −9…+9 |
| FM | 4 | 16-level frequency ladder | linear −9…+9 |
| 16-QAM | 4 | 4×4 grid /√10 | linear −9…+9 |

Channel: seeded Gaussian noise at a chosen SNR (dB). Decision:
nearest constellation point. Symbol i lands at stack level
`base_level + i`, so frame order is preserved as tower ascent.
Frames carry `data_state=SIMULATED`, `live_rf=UNAVAILABLE`, symbol
error count/rate, digital-root checksum, and a SHA-256 digest over
the canonical frame JSON.

## Boundaries

- `external_actions_enabled=false`, `physical_commands_enabled=false`.
- No network, no SDR/hardware, no live spectrum, no transmission.
- “Irradiated insight” is the symbolic frame of the piece, not a
  radiation measurement or claim.
