# Problem 949: https://projecteuler.net/problem=949

from bisect import bisect_left
from collections import Counter
from itertools import accumulate

import numpy as np
from sympy import ZZ, ring


def count(values, k, target, exact=False):
    freq = Counter(values.tolist())
    _, x = ring("x", ZZ)
    p = sum(c * x**s for s, c in freq.items())
    half = {s: int(c) for (s,), c in (p ** (k // 2)).items()}

    if not exact:
        sums = sorted(half)
        prefix = list(accumulate(map(half.get, sums), initial=0))

    total = 0
    for v, c in freq.items():
        for s, ways in half.items():
            limit = target - v - s
            if exact:
                matches = half.get(limit, 0)
            else:
                matches = prefix[bisect_left(sums, limit)]
            total += c * ways * matches
    return total


def solve():
    n, k = 20, 7
    scale = 2 ** (n - 1)
    left = right = np.array([scale, 0])

    for _ in range(1, n):
        left = np.tile(left, 2)
        right = np.repeat(right, 2)
        stable = left < right
        lo, hi = left[stable], right[stable]
        step = scale // 2
        while np.any(lo < hi):
            v = (lo // step + 1) * step
            take = v < hi
            lo[take] = hi[take] = v[take]
            step //= 2
        left[stable] = right[stable] = lo

    target = k * scale // 2
    total = count(left, k, target)
    total += count(left[stable], k, target, exact=True)
    return total % 1_001_001_011


if __name__ == "__main__":
    print(solve())
