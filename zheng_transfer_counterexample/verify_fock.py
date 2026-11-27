"""Check the single-photon amplifier sector weights and strict upper bound."""

from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb


def main():
    rails = 16
    cutoff = 128
    weight = Fraction(1, 2 ** (rails + 1))
    checked_mass = Fraction(0)
    checked_inverse_moment = Fraction(0)

    with localcontext() as context:
        context.prec = 70
        log_two = Decimal(2).ln()
        partial_sum = Decimal(0)
        for k in range(cutoff + 1):
            environment_dim = comb(k + rails - 1, rails - 1)
            receiver_dim = comb(k + rails, rails - 1)
            denominator = rails * 2 ** (k + rails + 1)
            assert Fraction((k + rails) * environment_dim, denominator) == weight
            assert Fraction((k + 1) * receiver_dim, denominator) == weight
            assert Fraction(receiver_dim, environment_dim) == Fraction(k + rails, k + 1)

            checked_mass += weight
            checked_inverse_moment += weight / (k + 1)
            decimal_weight = Decimal(weight.numerator) / Decimal(weight.denominator)
            log_dimension_ratio = (Decimal(k + rails) / Decimal(k + 1)).ln()
            partial_sum += decimal_weight * log_dimension_ratio / log_two

            ratio = Fraction(k + rails + 1, 2 * (k + 1))
            if k < cutoff:
                weight *= ratio

        # The recurrence ratio decreases with k, so its current value
        # bounds all subsequent ratios in the omitted tail.
        assert 0 < ratio < 1
        tail_bound = weight * ratio / (1 - ratio)
        assert 0 < 1 - checked_mass <= tail_bound < Fraction(2, 10**23)

        # This full moment is the integral of the weight generating function.
        inverse_moment = (1 - Fraction(1, 2**rails)) / rails
        assert 0 < inverse_moment - checked_inverse_moment <= tail_bound / (cutoff + 2)
        jensen_argument = 1 + (rails - 1) * inverse_moment
        assert jensen_argument == Fraction(2031601, 1048576) < 2
        assert rails == 2**4  # Every summand's logarithm is at most four.

        print("Exact sector, Jensen, and tail checks passed.")
        print(f"Coherent information per group (approx.): {partial_sum:.12f}")
        print(f"Coherent information per mode (approx.): {partial_sum / rails:.12f}")


if __name__ == "__main__":
    main()
