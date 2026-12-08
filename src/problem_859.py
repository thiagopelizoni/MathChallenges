# Problem 859: https://projecteuler.net/problem=859

import numpy as np


def solve(n=300):
    values = [0] * (n + 1)
    ways = np.zeros((n + 1, 2 * n + 1), dtype=object)
    ways[0, n] = 1

    for size in range(1, n + 1):
        if size % 2:
            value = max(0, 2 * values[(size - 1) // 2] + 1)
        else:
            value = min(0, 2 * values[(size - 2) // 2] - 1)
        values[size] = value

        for rest in range(n - size + 1):
            left = n - rest
            right = n + rest + 1
            ways[size + rest, left + value:right + value] += ways[rest, left:right]

    return sum(ways[n, :n + 1])


if __name__ == "__main__":
    print(solve())
