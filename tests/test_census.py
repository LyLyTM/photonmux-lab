import unittest
from fractions import Fraction

from photonmux_lab import census as c


class TestPhotonmuxCensus(unittest.TestCase):
    def test_previous_spacing(self):
        self.assertEqual(c.previous_spacing_ghz(), Fraction(244, 5))  # 48.8

    def test_total_span(self):
        self.assertEqual(c.total_span_ghz(), Fraction(4819, 10))  # 481.9 GHz

    def test_previous_modes_same_span(self):
        # 79/8 intervals + 1 = 87/8 = 10.875 modes at the old spacing
        self.assertEqual(c.previous_modes_in_same_span(), Fraction(87, 8))

    def test_pairs(self):
        self.assertEqual(c.mode_pairs(), 3160)
        self.assertEqual(c.adjacent_pairs(), 79)
        self.assertEqual(c.adjacent_share(), Fraction(1, 40))  # 2.5%

    def test_visibility_margins(self):
        self.assertEqual(c.visibility_above_classical(), Fraction(7, 20))
        self.assertEqual(c.visibility_ratio_to_bound(), Fraction(17, 10))
        self.assertEqual(c.fraction_of_way_to_perfect(), Fraction(7, 10))

    def test_dip_suppression(self):
        self.assertEqual(c.zero_delay_coincidence_fraction(), Fraction(3, 20))
        self.assertEqual(c.suppression_below_classical_floor(), Fraction(10, 3))

    def test_average_hides_distribution(self):
        # Up to 30% of channels could sit at the classical bound, and up to
        # 15% at zero, with the same 0.85 average.
        self.assertEqual(c.max_fraction_at_or_below_classical(), Fraction(3, 10))
        self.assertEqual(c.max_fraction_at_zero(), Fraction(3, 20))

    def test_average_bound_sanity(self):
        # Mean 1 forces p=0; mean 1/2 allows p=1.
        self.assertEqual(c.max_fraction_at_or_below_classical(Fraction(1)), 0)
        self.assertEqual(
            c.max_fraction_at_or_below_classical(Fraction(1, 2)), 1)

    def test_span_range_toy(self):
        low, high = c.span_range_ghz()
        self.assertEqual(low, Fraction(4514, 10))   # 74 * 6.1
        self.assertEqual(high, Fraction(5063, 10))  # 83 * 6.1

    def test_resonances(self):
        self.assertEqual(c.resonances_to_match(), 160)

    def test_mismatch_share(self):
        self.assertEqual(
            c.mismatch_share_of_spacing(Fraction(61, 100)), Fraction(1, 10))

    def test_density_gain_is_eightfold(self):
        self.assertEqual(c.previous_spacing_ghz() / c.SPACING_GHZ, 8)


if __name__ == "__main__":
    unittest.main()
