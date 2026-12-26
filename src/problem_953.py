# Problem 953: https://projecteuler.net/problem=953

from math import isqrt

import numpy as np
from sympy import integer_nthroot, sieve


def extensions(start, count):
    rows = np.repeat(np.arange(len(start)), count)
    offset = count.cumsum() - count
    cols = np.arange(len(rows)) + (start - offset)[rows]
    return rows, cols


def square_sum(n):
    return n * (n + 1) // 2 * (2 * n + 1) // 3


def solve():
    limit = 10**14
    mod = 10**9 + 7
    total = square_sum(isqrt(limit))

    bound = isqrt(limit // 2)
    primes = np.fromiter(sieve.primerange(2, 2 * bound + 1), dtype=np.int64)
    prime = np.zeros(2 * bound + 1, dtype=bool)
    prime[primes] = True
    squares = primes[primes <= bound] ** 2
    cubes = primes[primes <= integer_nthroot(limit, 3)[0]] ** 3

    products = np.array([1])
    nim = np.array([0])
    start = np.array([0])
    while True:
        stop = np.searchsorted(cubes, limit // products, side="right")
        rows, cols = extensions(start, np.maximum(stop - start, 0))
        if not len(rows):
            break

        products = products[rows] * primes[cols]
        nim = nim[rows] ^ primes[cols]
        start = cols + 1
        even = nim % 2 == 0
        base = products[even]
        target = nim[even]
        first = start[even]

        stop = np.searchsorted(squares, limit // base, side="right")
        count = np.maximum(stop - first, 0)
        ends = count.cumsum()
        lo = 0
        while lo < len(count):
            hi = ends.searchsorted(ends[lo] + len(squares), side="right")
            rows, cols = extensions(first[lo:hi], count[lo:hi])
            rows += lo
            lo = hi

            q = primes[cols]
            p = target[rows] ^ q
            keep = np.logical_and(p > q, prime[p])
            kernels = base[rows[keep]] * q[keep] * p[keep]
            kernels = kernels[kernels <= limit]
            t = np.sqrt(limit // kernels).astype(np.int64)
            total += int(((kernels % mod) * (square_sum(t) % mod) % mod).sum())

    return total % mod


if __name__ == "__main__":
    print(solve())
