# Problem 923: https://projecteuler.net/problem=923

from math import comb

import numpy as np


def solve():
    m, w = 8, 64
    mod = 10**9 + 7
    scores = np.zeros((w, 2 * w + 1), dtype=np.int64)

    for a in range(1, w):
        for b in range(1, w - a):
            s = a + b
            for k in range(1, w - s + 1):
                r = k * b % s
                if r:
                    scores[0, w + r - a] += 1
                else:
                    scores[s, w + b] += 1

    dp = [np.zeros(2 * i * w + 1, dtype=np.int64) for i in range(m + 1)]
    dp[0][0] = 1

    for right in scores[::-1]:
        if not right.any():
            continue
        down = right[::-1]
        for i in reversed(range(m)):
            ways = dp[i]
            for j in range(i + 1, m + 1):
                turn = right if j % 2 else down
                ways = np.convolve(ways, turn) % mod
                dp[j] = (dp[j] + comb(j, i) * ways) % mod

    return int(dp[m][m * w + 1:].sum() % mod)


if __name__ == "__main__":
    print(solve())
