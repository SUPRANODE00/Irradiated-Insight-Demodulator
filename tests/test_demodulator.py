import unittest

from irradiated_insight.demodulator import (
    demodulate, demodulate_frame, modulate, symbol_to_digit,
    symbols_to_text, text_to_symbols,
)


class DemodulatorTests(unittest.TestCase):
    def test_clean_channel_recovers_all_modulations(self):
        for modulation in ("AM", "FM", "BPSK", "QPSK", "QAM16"):
            symbols = text_to_symbols("INSIGHT", modulation)
            frame = demodulate_frame(symbols, modulation=modulation, snr_db=40.0)
            self.assertEqual(frame["symbol_errors"], 0, modulation)
            self.assertEqual(
                symbols_to_text(frame["recovered_symbols"], modulation), "INSIGHT"
            )

    def test_frame_lands_on_backbone(self):
        frame = demodulate_frame([0, 1, 2, 3], modulation="QPSK", snr_db=40.0)
        digits = [c["digit"] for c in frame["backbone_cells"]]
        self.assertEqual(digits, [-9, -3, 3, 9])
        self.assertEqual(frame["bcode_stream"],
                         "B-9.0.m0.T1 B-3.0.m1.T1 B+3.1.m2.T1 B+9.1.m3.T1")
        self.assertEqual(frame["data_state"], "SIMULATED")
        self.assertEqual(frame["live_rf"], "UNAVAILABLE")
        self.assertEqual(len(frame["sha256_digest"]), 64)

    def test_deterministic_seed(self):
        a = demodulate_frame([0, 3, 1, 2], modulation="QPSK", snr_db=5.0)
        b = demodulate_frame([0, 3, 1, 2], modulation="QPSK", snr_db=5.0)
        self.assertEqual(a["sha256_digest"], b["sha256_digest"])

    def test_symbol_digit_bounds(self):
        self.assertEqual(symbol_to_digit(0, "QAM16"), -9)
        self.assertEqual(symbol_to_digit(15, "QAM16"), 9)
        with self.assertRaises(ValueError):
            symbol_to_digit(16, "QAM16")
        with self.assertRaises(ValueError):
            modulate([0], "NOPE")

    def test_noisy_channel_still_decides(self):
        received = modulate([1] * 50, "BPSK", snr_db=0.0, seed=7)
        recovered = demodulate(received, "BPSK")
        self.assertEqual(len(recovered), 50)
        self.assertTrue(all(s in (0, 1) for s in recovered))


if __name__ == "__main__":
    unittest.main()
