# Problem 883: https://projecteuler.net/problem=883

from functools import cache
from math import isqrt

import numpy as np
from sympy import sieve


@cache
def sextant(n):
    total = 0
    for y in range(isqrt(n) + 1):
        total += (isqrt(4 * n - 3 * y * y) - y) // 2
    return total


def solve(r=10**6):
    limit = int(4 * r * r)
    m = isqrt(limit)
    pairs = np.ones(m + 1, dtype=np.int64)
    for p in sieve.primerange(2, m + 1):
        pairs[p::p] *= 2

    total = 2 * sextant(limit)
    for k in range(2, m + 1):
        n = limit // (k * k)
        if k % 3 != 1:
            n //= 3
        total += 6 * int(pairs[k]) * sextant(n)
    return total


if __name__ == "__main__":
    print(solve())
