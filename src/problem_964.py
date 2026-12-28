# Problem 964: https://projecteuler.net/problem=964

from fractions import Fraction
from math import comb, perm, prod


def solve():
    k = 7
    n = comb(k, 2) + 1
    favorable = n ** (k - 1)
    total = prod(perm(n, i) for i in range(1, k + 1))
    return f"{Fraction(favorable, total):.10e}"


if __name__ == "__main__":
    print(solve())
