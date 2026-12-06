# Problem 849: https://projecteuler.net/problem=849

from math import comb

import numpy as np


def solve(n=100):
    mod = 10**9 + 7
    pair_points = 4
    total = pair_points * comb(n, 2)
    ways = np.zeros((n + 1, total + 1), dtype=np.int64)
    ways[0, 0] = 1

    for score in range(pair_points * (n - 1) + 1):
        for k in range(1, n + 1):
            low = max(score, pair_points * comb(k, 2))
            high = min(k * score, total - (n - k) * score)
            if low <= high:
                counts = ways[k, low : high + 1]
                counts += ways[k - 1, low - score : high - score + 1]
                counts %= mod

    return int(ways[n, total])


if __name__ == "__main__":
    print(solve())
