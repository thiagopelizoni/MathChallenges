# Problem 874: https://projecteuler.net/problem=874

import numpy as np
from sympy import sieve


def solve():
    k = 7000
    n = sieve[k + 1]
    primes = np.array(list(sieve.primerange(n)), dtype=np.int64)
    top = int(primes[-1])
    loss = top - primes[::-1]

    r = -n % k
    limit = int((loss[r] * np.arange(1, k) // loss[1:]).max())
    best = np.zeros(limit + 1, dtype=np.int64)
    for d in range(1, limit + 1):
        m = min(d, k - 1)
        best[d] = (best[d - m : d][::-1] + loss[1 : m + 1]).min()

    return n * top - int(best[r::k].min())


if __name__ == "__main__":
    print(solve())
