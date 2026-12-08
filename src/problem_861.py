# Problem 861: https://projecteuler.net/problem=861

from itertools import combinations_with_replacement
from math import isqrt, prod

import numpy as np
from sympy import integer_nthroot, sieve


def prime_counts(n, primes):
    root = isqrt(n)
    x = np.arange(root + 1, dtype=np.int64)
    small = np.maximum(x - 1, 0)
    large = np.zeros_like(x)
    large[1:] = n // x[1:] - 1

    for p in primes:
        before = small[p - 1]
        square = p * p
        i = root // p
        j = min(root, n // square)
        large[1:i + 1] -= large[p:(i + 1) * p:p] - before
        large[i + 1:j + 1] -= small[n // (p * x[i + 1:j + 1])] - before
        small[square:] -= small[x[square:] // p] - before

    return small, large


def solve(n=10**12, first=2, last=10):
    root = isqrt(n)
    primes = list(sieve.primerange(2, root + 1))
    small, large = prime_counts(n, primes)

    def count(exps, q, start=0, used=()):
        e = exps[0]
        if len(exps) == 1:
            limit = q if e == 1 else integer_nthroot(q, e)[0]
            stop = int(small[limit] if limit <= root else large[n // limit])
            return max(0, stop - start) - sum(start <= i < stop for i in used)

        limit = integer_nthroot(q, e * exps.count(e))[0]
        stop = int(small[limit])
        rest = exps[1:]
        total = 0
        for i in range(start, stop):
            if i not in used:
                next_start = i + 1 if e == rest[0] else 0
                total += count(rest, q // primes[i]**e, next_start, used + (i,))
        return total

    total = 0
    r = 1
    while 2**r <= 2 * last:
        for exps in combinations_with_replacement(range(2 * last, 0, -1), r):
            d = prod(e + e % 2 for e in exps)
            if 2 * first <= d <= 2 * last:
                total += count(exps, n)
        r += 1
    return total


if __name__ == "__main__":
    print(solve())
