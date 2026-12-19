# Problem 919: https://projecteuler.net/problem=919

from math import isqrt

import numpy as np


def solve(limit=10**7):
    total = 0
    for n in range(1, isqrt(8 * limit) + 1):
        for k in (3, 5):
            lo = k * n // 4 + 1
            hi = isqrt(k * n * n // 2)
            m = np.arange(lo, hi + 1, dtype=np.int64)
            m = m[np.gcd(m, n) == 1]

            y = 2 * m * (2 * n - m)
            g = np.gcd(4 * m - k * n, y)
            p = (8 - k) * m * n // g
            count = limit // p
            total += int((p * count * (count + 1) // 2).sum())

    return total


if __name__ == "__main__":
    print(solve())
