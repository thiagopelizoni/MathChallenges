# Problem 890: https://projecteuler.net/problem=890

from math import isqrt

import numpy as np


def partitions(n):
    mod = 10**9 + 7
    base = isqrt(mod) + 1
    numerator = np.array([1], dtype=np.int64)
    binom = np.array([1], dtype=np.int64)

    while n:
        n, parity = divmod(n, 2)
        binom = np.append(binom, 0)
        binom[1:] += binom[:-1]
        binom %= mod

        high, low = np.divmod(binom, base)
        a = np.convolve(numerator, high)[parity::2]
        b = np.convolve(numerator, low)[parity::2]
        numerator = ((a % mod) * base + b) % mod

    return int(numerator[0])


def solve():
    return partitions(7**777)


if __name__ == "__main__":
    print(solve())
