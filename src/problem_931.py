# Problem 931: https://projecteuler.net/problem=931

from math import isqrt

import numpy as np
from sympy import sieve


def solve():
    n = 10**12
    mod = 715827883
    root = isqrt(n)

    def triangular(x):
        x = x % mod
        return x * (x + 1) // 2 % mod

    large = n // np.arange(1, n // (root + 1) + 1)
    x = np.concatenate((large, np.arange(root, 0, -1)))
    size = len(x)
    count = x - 1
    sums = triangular(x) - 1
    total = 0

    for p in sieve.primerange(2, root + 1):
        power = p * p
        end = n // power if power > root else size - power + 1
        y = x[:end] // p
        idx = np.where(y <= root, size - y, n // y - 1)
        before = size - (p - 1)
        count[:end] -= count[idx] - count[before]
        sums[:end] -= p * (sums[idx] - sums[before])
        sums[:end] %= mod

        while power <= n:
            total += (p - 1) * triangular(n // power)
            power *= p

    weights = -np.diff(sums - 2 * count, append=0) % mod
    total += int(np.sum(weights * triangular(n // x) % mod))
    return total % mod


if __name__ == "__main__":
    print(solve())
