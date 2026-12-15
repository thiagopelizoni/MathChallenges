# Problem 897: https://projecteuler.net/problem=897

import numpy as np
from scipy.optimize import brentq


def side(a, b, steps):
    xs = [b]
    for _ in range(steps):
        slope = 4 * b**3
        c = brentq(lambda x: (a + x) * (a**2 + x**2) - slope, b, 2 * b - a)
        xs.append(c)
        a, b = b, c
    return xs


def solve():
    n = 101
    m = n // 2

    def vertices(r):
        left = side(-1, r, m)
        right = side(-r, 1, m - 1)
        return np.array([-x for x in reversed(left)] + right)

    def gap(r):
        x = vertices(r)
        return x[0] + x[-1]

    r = brentq(gap, 1 / 2, 1)
    x = vertices(r)
    x /= x[-1]
    return f"{np.trapezoid(1 - x**4, x):.9f}"


if __name__ == "__main__":
    print(solve())
