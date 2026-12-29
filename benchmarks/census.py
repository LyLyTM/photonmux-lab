"""Print census tables for arXiv:2612.44154 (run: python -m benchmarks.census
from the repo root, or python benchmarks/census.py)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from photonmux_lab import census as c  # noqa: E402


def fmt(x: Fraction) -> str:
    return f"{x} = {float(x):.4f}"


def main() -> None:
    print("== Multiplexing geometry ==")
    print(f"modes ~{c.MODES}, spacing {fmt(c.SPACING_GHZ)} GHz")
    print(f"implied previous spacing {fmt(c.previous_spacing_ghz())} GHz")
    print(f"total span (79 intervals) {fmt(c.total_span_ghz())} GHz")
    print(f"old-spacing modes in same span {fmt(c.previous_modes_in_same_span())}")
    print(f"mode pairs {c.mode_pairs()}, adjacent {c.adjacent_pairs()} "
          f"({fmt(c.adjacent_share())} of pairs)")
    print(f"resonances to match across 2 sources {c.resonances_to_match()}")
    low, high = c.span_range_ghz()
    print(f"toy 'approximately 80' = 75..84 span {fmt(low)} .. {fmt(high)} GHz")

    print("\n== Visibility 0.85 vs classical bound 0.5 ==")
    print(f"above bound {fmt(c.visibility_above_classical())}, "
          f"ratio {fmt(c.visibility_ratio_to_bound())}x")
    print(f"fraction of way classical->perfect {fmt(c.fraction_of_way_to_perfect())}")
    print(f"toy zero-delay coincidence fraction {fmt(c.zero_delay_coincidence_fraction())}")
    print(f"suppression below classical floor {fmt(c.suppression_below_classical_floor())}x")

    print("\n== What an average alone cannot rule out (toy extremes) ==")
    print(f"max fraction of channels at/below classical bound: "
          f"{fmt(c.max_fraction_at_or_below_classical())}")
    print(f"max fraction at V=0 (rest perfect): {fmt(c.max_fraction_at_zero())}")
    for mean in (Fraction(70, 100), Fraction(80, 100), Fraction(85, 100),
                 Fraction(90, 100), Fraction(95, 100)):
        print(f"  mean {float(mean):.2f} -> max at/below bound "
              f"{fmt(c.max_fraction_at_or_below_classical(mean))}")


if __name__ == "__main__":
    main()
