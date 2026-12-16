# Problem 901: https://projecteuler.net/problem=901

import numpy as np
from scipy.optimize import fixed_point


def solve():
    eps = np.finfo(float).eps
    n = 2
    while n * n * np.exp(2 - n) > eps:
        n += 1

    def step(d):
        gaps = np.log(d[1:])
        return np.append(np.cumsum(gaps), d[-1])

    start = np.full(n, n * n, dtype=float)
    d = fixed_point(step, start, xtol=eps, method="iteration")
    hours = d[0] + np.dot(d[1:], np.exp(-d[:-1]))
    return f"{hours:.9f}"


if __name__ == "__main__":
    print(solve())
