# Problem 881: https://projecteuler.net/problem=881

from math import comb, prod

import numpy as np
from sympy import integer_log, prime


def solve():
    target = 10**4
    k = 1
    while comb(k, k // 2) < target:
        k += 1

    primes = [prime(i) for i in range(1, k + 1)]
    best = prod(primes)

    def search(n, i, max_exp, levels):
        nonlocal best
        for e in range(1, max_exp + 1):
            n *= primes[i]
            if n >= best:
                break

            counts = np.convolve(levels, np.ones(e + 1, dtype=np.int64))
            if counts.max() >= target:
                best = n
                break
            search(n, i + 1, e, counts)

    max_exp, _ = integer_log(best, 2)
    search(1, 0, max_exp, [1])
    return best


if __name__ == "__main__":
    print(solve())
