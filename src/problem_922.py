# Problem 922: https://projecteuler.net/problem=922

import numpy as np
from scipy.linalg import hadamard


def solve():
    w = 64
    limit = w - 3
    order = 1
    while order <= limit:
        order *= 2

    counts = np.zeros((order, 2 * limit + 1), dtype=object)
    for a in range(1, w - 1):
        for b in range(1, w - a):
            counts[:w - a - b, limit + b - a] += 1

    ties = []
    for row in hadamard(order) @ counts:
        pairs = np.convolve(row, row)
        fours = np.convolve(pairs, pairs)
        ties.append(fours @ fours)

    total = counts.sum() ** 8
    losing_ties = sum(ties) // order
    return ((total + ties[0]) // 2 - losing_ties) % (10**9 + 7)


if __name__ == "__main__":
    print(solve())
