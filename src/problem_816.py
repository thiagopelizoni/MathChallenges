# Problem 816: https://projecteuler.net/problem=816

import numpy as np
from scipy.spatial import KDTree


def solve(n=2_000_000):
    s = 290797
    modulus = 50515093
    points = np.empty((n, 2))
    for i in range(n):
        x = s
        y = x * x % modulus
        points[i] = x, y
        s = y * y % modulus

    tree = KDTree(points)
    distances, _ = tree.query(points, k=[2])
    return f"{distances.min():.9f}"


if __name__ == "__main__":
    print(solve())
