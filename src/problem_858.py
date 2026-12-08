# Problem 858: https://projecteuler.net/problem=858

from collections import defaultdict
from math import isqrt, prod

import numpy as np
from sympy import factorint, integer_log, primerange


def solve(n=800):
    mod = 10**9 + 7
    root = isqrt(n)
    primes = list(primerange(2, root + 1))
    shape = tuple(integer_log(n, p)[0] + 1 for p in primes)
    factors = [factorint(k) for k in range(1, n + 1)]

    smooth = np.zeros(shape, dtype=np.int64)
    for f in factors:
        if all(p <= root for p in f):
            smooth[tuple(f.get(p, 0) for p in primes)] += 1
    for axis in range(len(shape)):
        np.cumsum(smooth, axis=axis, out=smooth)

    powers = [pow(2, k, mod) for k in range(n + 1)]
    total = np.array(powers, dtype=np.int64)[smooth]
    groups = defaultdict(list)
    for p in primerange(root + 1, n + 1):
        groups[n // p].append(p)

    count = np.zeros_like(smooth)
    k = 0
    for m, group in sorted(groups.items()):
        while k < m:
            f = factors[k]
            count[tuple(slice(f.get(p, 0), None) for p in primes)] += 1
            k += 1

        weights = []
        for c in range(m + 1):
            ways = powers[c] - 1
            weights.append(prod(1 + p * ways for p in group) % mod)
        total = total * np.array(weights, dtype=np.int64)[count] % mod

    for axis, p in enumerate(primes):
        weights = np.array([pow(p, e, mod) for e in range(shape[axis])], dtype=np.int64)
        weights = -np.diff(weights, append=0)
        dims = [1] * len(shape)
        dims[axis] = shape[axis]
        total = total * weights.reshape(dims) % mod

    return int(total.sum()) % mod


if __name__ == "__main__":
    print(solve())
