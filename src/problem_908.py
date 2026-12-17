# Problem 908: https://projecteuler.net/problem=908

from itertools import accumulate

import numpy as np
from sympy import primerange


def period_sums(n):
    primes = list(primerange(3, 2 * n))
    sums = []

    def extend(m, r, start):
        sums.append((m, r))
        for i in range(start, len(primes)):
            p = primes[i]
            prev, squares = 1, (p + 1) // 2
            if r * squares > n:
                break

            q = p
            while r * squares <= n:
                extend(m * q, r * squares, i + 1)
                prev, squares = squares, prev + q * (p - 1) // 2
                q *= p

    power = 1
    while power <= n:
        extend(power, power, 0)
        power *= 2
    return sums


def solve(n=10**4):
    mod = 1111211113
    sums = period_sums(n)
    top = max(m - r for m, r in sums)

    def mul(a, b):
        return a * b % mod

    fact = list(accumulate(range(1, top + 1), mul, initial=1))
    last = pow(fact[-1], -1, mod)
    inv = accumulate(range(top, 0, -1), mul, initial=last)
    invfact = np.fromiter(inv, np.int64)[::-1]

    counts = np.zeros(n + 1, dtype=np.int64)
    for m, r in sums:
        free = m - r
        k = min(free, n - r)
        row = fact[free] * invfact[:k + 1] % mod
        counts[r:r + k + 1] += row * invfact[free - k:free + 1][::-1] % mod

    for k in range(1, n // 2 + 1):
        counts[2 * k::k] -= counts[k] % mod
    return int(counts.sum() % mod)


if __name__ == "__main__":
    print(solve())
