# 𖤐 Irradiated Insight Demodulator

**D3M13N 𖤐 CAPSULECRAFT** · Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT

A **SIMULATED** signal demodulator whose recovered symbols land directly on
the **backbone circuitry generator** — insight radiating through the backbone
circuit, one B-code at a time.

- Live site: https://supranode00.github.io/Irradiated-Insight-Demodulator/
- Data state: **SIMULATED** · Live RF: **UNAVAILABLE**
- `external_actions_enabled=false` · `physical_commands_enabled=false`
- Browser/Python simulation only: no network calls, no live telemetry,
  no physical commands, no hardware pairing.

## The backbone (integrated)

Two signed rows — **−9…0** and **0…+9** — sharing the **ZERO-ADAPTIVE 0**
where the fold crosses `−d → 0 → +d`. Each digit stacks above itself at level
`m = 0, 1, 2, …` without bound, so every digit is an infinite tower with a
tunnel running vertically through its centre connecting all levels. Every
cell carries the supplemental binary bit — **0** on the negative side, **1**
on the positive, **0/1** at zero — so the whole matrix reads in signed digits
and binary at once. The radiating circuit is row bus + tunnel + fold, phase
advancing per tick. **B-codes** address any cell in any stack: `B-9.0.m3.T1`.
The alphabet is empowered the same way: **A=1 … Z=26**, each letter owning a
1–9 digital-root tower, words becoming continuous B-code transmission.

One honest label throughout: *infinite* means **unbounded addressing with a
finite render window** — model accounting, no infinite-energy claim.

## The demodulator

Synthetic **AM / FM / BPSK / QPSK / 16-QAM** symbol streams are generated,
passed through a seeded simulated channel (configurable SNR), and demodulated
by nearest-constellation decision in pure Python and in the browser. Each
recovered symbol maps onto the signed backbone row −9…+9 with its supplemental
bit, rising one stack level `m` per symbol, so a demodulated frame reads as a
continuous B-code transmission through the digit towers. Every frame carries a
SHA-256 provenance digest and the SIMULATED label.

## Run it

```bash
python -m irradiated_insight.cli --text "INSIGHT" --modulation QPSK
python -m irradiated_insight.cli --word CAPSULECRAFT
python -m irradiated_insight.cli --bcode B-9.0.m3.T1
python -m irradiated_insight.cli --digit -9 --level 3
make test
```

Or open `index.html` — tower grid with tunnels, demodulator panel lighting
the recovered cells, and the A–Z empowerment grid. Zero network calls
(CSP `default-src 'none'`).

## Layout

- `irradiated_insight/backbone.py` — backbone circuitry generator: cells,
  B-codes, fold, stack windows, alphabet towers, radiating circuit.
- `irradiated_insight/demodulator.py` — synthetic modulations, simulated
  channel, demodulation, symbol→digit mapping, frame digests.
- `irradiated_insight/cli.py` — offline CLI.
- `index.html` — single-file browser console (GitHub Pages).
- `tests/` — unit tests for backbone and demodulator.
- `docs/backbone-demodulator.md` — design notes and variables.

## Variables

`d` signed digit −9…+9 · `b` supplemental bit · `m` stack level (unbounded) ·
`T` tunnel index · `φ` phase (degrees, per tick) · SNR in dB for the
simulated channel.

## Sponsor / recognition

Sponsor name: _(blank — Erik supplies)_
Sponsor amount / link: _(blank — Erik supplies)_
Recognition is promised only with written confirmation from the sponsor.

## License

All rights reserved — Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT.
Simulation and presentation use; no live RF, telemetry, or physical control.
