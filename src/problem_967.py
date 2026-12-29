# Problem 967: https://projecteuler.net/problem=967

from itertools import combinations
from math import prod

import numpy as np
from sympy import primerange


def products(primes, n):
    groups = []
    for k in range(len(primes) + 1):
        values = map(prod, combinations(primes, k))
        ds = sorted(d for d in values if d <= n)
        if not ds:
            break
        groups.append(np.array(ds, dtype=np.int64))
    return groups


def solve(n=10**18, bound=120):
    primes = list(primerange(2, bound + 1))
    ones = products([p for p in primes if p % 3 == 1], n)
    twos = products([p for p in primes if p % 3 == 2], n)

    total = 0
    row = np.array([1, 0, 0])
    for xs in ones:
        quotients = n // xs
        coeff = row
        for ys in twos:
            if coeff[0]:
                count = 0
                for q in quotients:
                    if q < ys[0]:
                        break
                    end = ys.searchsorted(q, side="right")
                    count += (q // ys[:end]).sum()
                total += int(coeff[0]) * int(count)
            coeff = np.roll(coeff, 2) - coeff
        row = np.roll(row, 1) - row
    return total


if __name__ == "__main__":
    print(solve())
