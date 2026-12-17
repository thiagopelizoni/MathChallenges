# Problem 910: https://projecteuler.net/problem=910

import numpy as np
from sympy.ntheory.modular import crt


def solve():
    a, b, c, d, e = 12, 345678, 9012345, 678, 90
    mods = 2**9, 5**9
    residues = []

    for m in mods:
        x = np.arange(m, dtype=np.int64)
        f = np.fromiter((pow(n, c, m) for n in range(m)), dtype=np.int64)
        f = (x + 1) * f % m

        for k in [b + 1] + [b] * a:
            y = x * f % m
            while k:
                if k % 2:
                    y = f[y]
                f = f[f]
                k //= 2
            f = y

        residues.append((int(f[d % m]) + e) % m)

    return crt(mods, residues)[0]


if __name__ == "__main__":
    print(solve())
