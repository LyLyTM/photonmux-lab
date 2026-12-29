"""Exact-arithmetic census of the numbers in the arXiv:2612.44154 abstract.

Only the official abstract was read. Nothing here reproduces the experiment;
every quantity is exact Fraction arithmetic on the published figures
(~80 modes, 6.1 GHz spacing, ~1/8 of previous spacing, average HOM
visibility 0.85) plus clearly-labelled toy bounds.
"""
from fractions import Fraction
from math import comb

MODES = 80                       # "approximately 80 modes"
SPACING_GHZ = Fraction(61, 10)   # 6.1 GHz
SPACING_RATIO = Fraction(1, 8)   # "about one-eighth of the spacing in previous..."
VISIBILITY = Fraction(85, 100)   # average HOM visibility 0.85
CLASSICAL_BOUND = Fraction(1, 2)  # classical HOM visibility bound


def previous_spacing_ghz() -> Fraction:
    """Implied previous multichannel spacing: 6.1 / (1/8) = 48.8 GHz."""
    return SPACING_GHZ / SPACING_RATIO


def total_span_ghz(modes: int = MODES) -> Fraction:
    """Span from first to last mode: (modes - 1) * spacing."""
    return (modes - 1) * SPACING_GHZ


def previous_modes_in_same_span() -> Fraction:
    """Intervals of the old spacing fitting in the new span, + 1 mode."""
    return total_span_ghz() / previous_spacing_ghz() + 1


def mode_pairs(modes: int = MODES) -> int:
    return comb(modes, 2)


def adjacent_pairs(modes: int = MODES) -> int:
    return modes - 1


def adjacent_share(modes: int = MODES) -> Fraction:
    return Fraction(adjacent_pairs(modes), mode_pairs(modes))


def visibility_above_classical() -> Fraction:
    return VISIBILITY - CLASSICAL_BOUND


def visibility_ratio_to_bound() -> Fraction:
    return VISIBILITY / CLASSICAL_BOUND


def fraction_of_way_to_perfect() -> Fraction:
    """(V - 1/2) / (1 - 1/2): how far past classical toward V = 1."""
    return (VISIBILITY - CLASSICAL_BOUND) / (1 - CLASSICAL_BOUND)


def zero_delay_coincidence_fraction() -> Fraction:
    """Toy HOM dip depth: coincidence fraction at zero delay = 1 - V."""
    return 1 - VISIBILITY


def suppression_below_classical_floor() -> Fraction:
    """Classical floor coincidence (1/2) over observed dip (1 - V)."""
    return CLASSICAL_BOUND / zero_delay_coincidence_fraction()


def max_fraction_at_or_below_classical(mean: Fraction = VISIBILITY) -> Fraction:
    """Worst case consistent with a mean: fraction p of channels exactly at
    the classical bound 1/2 and the rest perfect (1) gives mean 1 - p/2,
    so p = 2(1 - mean). An average alone cannot rule this out."""
    return 2 * (1 - mean)


def max_fraction_at_zero(mean: Fraction = VISIBILITY) -> Fraction:
    """Extreme toy: fraction at V=0, rest at V=1, same mean."""
    return 1 - mean


def span_range_ghz(low: int = 75, high: int = 84) -> tuple[Fraction, Fraction]:
    """'Approximately 80' has no stated tolerance; toy 75..84 span range."""
    return total_span_ghz(low), total_span_ghz(high)


def resonances_to_match(modes: int = MODES) -> int:
    """Two independent sources x modes: pairwise-matched resonances."""
    return 2 * modes


def mismatch_share_of_spacing(mismatch_ghz: Fraction) -> Fraction:
    return mismatch_ghz / SPACING_GHZ
