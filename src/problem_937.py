# Problem 937: https://projecteuler.net/problem=937

import numpy as np
from sympy import sieve


def solve(n=10**8):
    mod = 10**9 + 7
    sign = np.array([1], dtype=np.int8)
    while len(sign) < n:
        sign = np.concatenate((sign, -sign))

    changes = np.ones(n, dtype=np.int8)
    for p in sieve.primerange(n + 1):
        if p % 8 in (1, 3):
            continue

        m = n // p
        if m < p:
            values = sign[:m + 1]
        else:
            v = np.ones(m + 1, dtype=np.int32)
            v[0] = 0
            q = p
            while q <= m:
                v[q::q] += 1
                q *= p
            np.cumsum(v, dtype=np.int32, out=v)
            values = sign[v]
        changes[p - 1::p] *= values[:-1] * values[1:]

    np.cumprod(changes, dtype=np.int8, out=changes)
    fact = 1
    total = 0
    for k, s in enumerate(memoryview(changes), 1):
        fact = fact * k % mod
        if s == 1:
            total += fact
    return total % mod


if __name__ == "__main__":
    print(solve())
