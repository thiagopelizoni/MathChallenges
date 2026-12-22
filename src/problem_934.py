# Problem 934: https://projecteuler.net/problem=934

import numpy as np
from sympy import nextprime


def solve():
    n = 10**17
    residues = np.array([0], dtype=np.int64)
    period = 1
    remaining = n
    total = 0
    p = 1

    while remaining:
        p = nextprime(p)
        if period <= n:
            inv = pow(period, -1, p)
            base = residues % p
            groups = []
            for r in range(0, p, 7):
                k = (r - base) * inv % p
                groups.append(residues + period * k)
            residues = np.concatenate(groups)
            period *= p

            blocks, tail = divmod(n, period)
            count = blocks * len(residues) + np.count_nonzero(residues <= tail) - 1
            if period > n:
                residues = residues[residues <= n]
                residues = residues[residues > 0]
        else:
            residues = residues[residues % p % 7 == 0]
            count = len(residues)

        total += p * (remaining - count)
        remaining = count

    return total


if __name__ == "__main__":
    print(solve())
