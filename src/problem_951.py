# Problem 951: https://projecteuler.net/problem=951

from fractions import Fraction
from math import comb

import numpy as np


def solve(n=26):
    bias = [Fraction(1), Fraction(-1)]
    for k in range(2, n + 1):
        bias.append(-(bias[k - 1] + bias[k - 2]) / 2)

    run = [0] + [int(b != 0) for b in bias[1:]]
    ways = np.zeros(n + 1, dtype=object)
    ways[0] = 1
    unfair = 0
    for _ in range(n):
        prev = ways[n]
        ways = np.convolve(ways, run)[:n + 1]
        unfair += 2 * ways[n] * (ways[n] + prev)

    return comb(2 * n, n) - unfair


if __name__ == "__main__":
    print(solve())
