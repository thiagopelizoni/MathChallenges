# Problem 965: https://projecteuler.net/problem=965

from decimal import Decimal
from itertools import accumulate

from sympy import sieve


def solve():
    n = 10**4
    total = Decimal(0)
    for k, mu in enumerate(sieve.mobiusrange(1, n + 1), 1):
        if mu == 0:
            continue
        m = n // k
        tails = accumulate(Decimal(1) / b for b in range(m, 0, -1))
        area = sum(h / d**2 for d, h in enumerate(tails, 1))
        total += mu * area / k**3

    return f"{total / 2:.13f}"


if __name__ == "__main__":
    print(solve())
