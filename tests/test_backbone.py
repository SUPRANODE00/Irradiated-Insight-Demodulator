import unittest

from irradiated_insight.backbone import (
    cell, digital_root, fold, letter_tower, parse_bcode,
    radiating_circuit, stack_window, supplemental_bit, word_transmission,
)


class BackboneTests(unittest.TestCase):
    def test_rows_share_zero_adaptive(self):
        window = stack_window(0, 1)[0]
        digits = [c["digit"] for c in window]
        self.assertEqual(digits, list(range(-9, 10)))
        self.assertEqual(digits.count(0), 1)

    def test_supplemental_bit(self):
        self.assertEqual(supplemental_bit(-9), "0")
        self.assertEqual(supplemental_bit(9), "1")
        self.assertEqual(supplemental_bit(0), "0/1")

    def test_bcode_round_trip(self):
        self.assertEqual(cell(-9, level=3).bcode, "B-9.0.m3.T1")
        self.assertEqual(cell(9, level=0).bcode, "B+9.1.m0.T1")
        parsed = parse_bcode("B-9.0.m3.T1")
        self.assertEqual((parsed.digit, parsed.level), (-9, 3))
        with self.assertRaises(ValueError):
            parse_bcode("B-9.1.m3.T1")  # wrong bit for negative digit
        with self.assertRaises(ValueError):
            parse_bcode("not-a-bcode")

    def test_unbounded_level_addressing(self):
        self.assertEqual(cell(5, level=10**9).bcode, "B+5.1.m1000000000.T1")
        with self.assertRaises(ValueError):
            cell(5, level=-1)
        with self.assertRaises(ValueError):
            cell(10)

    def test_fold_crossing(self):
        self.assertEqual(fold(4), [-4, 0, 4])
        self.assertEqual(fold(-4), [-4, 0, 4])
        self.assertEqual(fold(0), [0])

    def test_stack_window_finite_render(self):
        window = stack_window(base_level=7, levels=3)
        self.assertEqual(len(window), 3)
        self.assertEqual(window[0][0]["level"], 7)
        self.assertEqual(window[2][0]["level"], 9)

    def test_alphabet_towers(self):
        self.assertEqual(letter_tower("A")["value"], 1)
        self.assertEqual(letter_tower("Z")["value"], 26)
        self.assertEqual(letter_tower("Z")["digital_root"], 8)
        self.assertEqual(digital_root(999), 9)

    def test_word_transmission_rises_levels(self):
        result = word_transmission("AB")
        self.assertEqual(result["bcode_stream"], "B+1.1.m0.T1 B+2.1.m1.T1")

    def test_radiating_circuit_variables(self):
        circuit = radiating_circuit(0, level=2)
        self.assertEqual(circuit["row_bus"], "zero-adaptive")
        self.assertEqual(circuit["variables"]["b"], "0/1")
        self.assertEqual(circuit["data_state"], "SIMULATED")


if __name__ == "__main__":
    unittest.main()
