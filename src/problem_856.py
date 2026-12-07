# Problem 856: https://projecteuler.net/problem=856

from fractions import Fraction
from functools import cache
from math import factorial


def solve():
    ranks = 13
    suits = 4
    cards = ranks * suits

    @cache
    def draws(counts, last, n):
        if n == 0:
            return 0

        total = factorial(n)
        for k in range(1, len(counts)):
            choices = k * (counts[k] - (k == last))
            if choices:
                remaining = list(counts)
                remaining[k] -= 1
                remaining[k - 1] += 1
                total += choices * draws(tuple(remaining), k - 1, n - 1)
        return total

    counts = (0,) * suits + (ranks,)
    answer = Fraction(draws(counts, 0, cards), factorial(cards))
    return f"{answer:.8f}"


if __name__ == "__main__":
    print(solve())
