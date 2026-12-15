# Problem 898: https://projecteuler.net/problem=898

from bisect import bisect_right
from decimal import Decimal
from itertools import accumulate
from math import prod


def outcomes(rates):
    if not rates:
        yield 1, 1
        return

    p = rates[-1]
    q = 100 - p
    for weight, count in outcomes(rates[:-1]):
        yield weight * p * p, count
        yield weight * p * q, 2 * count
        yield weight * q * q, count


def solve():
    rates = range(25, 50)
    threshold = prod(p * (100 - p) for p in rates)
    mid = len(rates) // 2
    left = sorted(outcomes(rates[:mid]))
    weights = [w for w, count in left]
    prefix = list(accumulate((w * count for w, count in left), initial=0))

    score = 0
    for w, count in outcomes(rates[mid:]):
        below = bisect_right(weights, (threshold - 1) // w)
        through = bisect_right(weights, threshold // w)
        score += w * count * (2 * prefix[-1] - prefix[below] - prefix[through])

    probability = Decimal(score) / (2 * 100 ** (2 * len(rates)))
    return f"{probability:.10f}"


if __name__ == "__main__":
    print(solve())
