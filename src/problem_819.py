# Problem 819: https://projecteuler.net/problem=819

import numpy as np


def expected_steps(n):
    occupied = np.arange(n + 1) / n
    parents = np.zeros(n + 1)
    parents[1] = 1
    steps = np.zeros(n + 1)

    for k in range(2, n + 1):
        new_parent = parents[:-1] * (1 - occupied[:-1])
        parents *= occupied
        parents[1:] += new_parent
        fewer = parents[:k]
        steps[k] = (1 + fewer @ steps[:k]) / fewer.sum()

    return steps[n]


def solve():
    return f"{expected_steps(1000):.6f}"


if __name__ == "__main__":
    print(solve())
