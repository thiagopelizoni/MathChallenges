# Problem 942: https://projecteuler.net/problem=942

from math import isqrt

import numpy as np
from sympy import ZZ
from sympy.polys.galoistools import gf_eval


def solve():
    q = 74_207_281
    mod = 10**9 + 7
    n = isqrt(q) + 1

    coeff = np.zeros((n, n), dtype=np.int8)
    coeff.flat[0] = 1
    coeff.flat[1:q] = 2

    stop = q // 2 + 1
    for i in range(1, stop, n):
        x = np.arange(i, min(i + n, stop), dtype=np.int64)
        coeff.flat[x * x % q] = 0

    powers = [pow(2, i, mod) for i in range(n)]
    blocks = np.einsum("ij,j->i", coeff, powers, dtype=np.int64)
    return gf_eval(blocks[::-1].tolist(), pow(2, n, mod), mod, ZZ)


if __name__ == "__main__":
    print(solve())
