"""Check the rational inequalities used by the two capacity arguments."""

from fractions import Fraction


def amplifier_interval(gain, energy):
    lower = (gain - 1) * (energy + 1)
    upper = gain * energy + gain - 1
    return lower, upper


def main():
    eta = Fraction(2, 3)
    gain = Fraction(2)
    assert eta / (1 - eta) == gain / (gain - 1) == 2

    rails = 16
    lanes = 4
    assert 2**lanes == rails
    erasure_capacity = 1 - 2 * (1 - eta)
    lane_rate = Fraction(2, 7)
    assert lane_rate < erasure_capacity

    energy = Fraction(1, rails)
    rate = lane_rate * lanes / rails
    rate_supremum = erasure_capacity * lanes / rails
    low, high = amplifier_interval(gain, energy)
    assert (low, high) == (Fraction(17, 16), Fraction(9, 8))
    # Since low > 1, g'(x) < 1 throughout the amplifier interval.
    assert low > 1 and high - low == energy
    assert energy < rate == Fraction(1, 14) < rate_supremum == Fraction(1, 12)

    energy = Fraction(1, 10)
    low, high = amplifier_interval(gain, energy)
    assert (low, high) == (Fraction(11, 10), Fraction(6, 5))
    assert low > 1 and high - low == energy

    loss_low = (1 - eta) * energy
    loss_high = eta * energy
    assert (loss_low, loss_high) == (Fraction(1, 30), Fraction(1, 15))
    # The minimum derivative on the loss interval is log2(1 + 1/loss_high).
    assert 1 + 1 / loss_high == 2**4
    loss_lower_bound = 4 * (loss_high - loss_low)
    assert energy < Fraction(1, 8) < loss_lower_bound == Fraction(2, 15)

    print("Exact rate checks passed: 1/16 < 1/14 < 1/12; 1/10 < 1/8 < 2/15.")


if __name__ == "__main__":
    main()
