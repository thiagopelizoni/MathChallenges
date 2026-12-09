# Problem 865: https://projecteuler.net/problem=865
import numpy as np


def solve(n=10**4):
    mod = 998244353
    ways = np.zeros(n + 1, dtype=np.int64)
    ways[0] = 1
    total = 0

    for length in range(1, n + 1):
        following = np.zeros_like(ways)
        following[:-1] = ways[1:]
        following[2:] += 9 * ways[:-2]
        if length > 1:
            following[2] += ways[0]
        ways = following % mod
        total += int(ways[0])

    return total % mod


if __name__ == "__main__":
    print(solve())
