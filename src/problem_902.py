# Problem 902: https://projecteuler.net/problem=902

from math import factorial, gcd, lcm

import numpy as np


def solve():
    m = 100
    mod = 10**9 + 7
    n = m * (m + 1) // 2
    powers = factorial(m)

    tau = mod * np.arange(1, n + 1, dtype=np.int64) % n
    ends = np.cumsum(np.arange(1, m))
    cycles = np.split(tau.argsort(), ends)

    digits = np.zeros(n, dtype=np.int64)
    for a, x in enumerate(cycles, 1):
        for b, y in enumerate(cycles, 1):
            g = gcd(a, b)
            phase = (np.arange(a)[:, None] - np.arange(b)) % g
            counts = np.bincount(phase[x[:, None] > y], minlength=g)
            inversions = np.sum(counts[phase], axis=1, where=x[:, None] < y)
            digits[x] += inversions * (powers // lcm(a, b) % mod)

    total = 0
    for i, digit in enumerate(digits):
        total = (total * (n - i) + int(digit)) % mod
    return (total + powers) % mod


if __name__ == "__main__":
    print(solve())
