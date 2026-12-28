# Problem 966: https://projecteuler.net/problem=966

from math import asin, fsum, hypot, pi, sqrt

from scipy.optimize import brentq


def intersection(a, b, c):
    s = (a + b + c) / 2
    area = sqrt(s * (s - a) * (s - b) * (s - c))
    r = sqrt(area / pi)
    sides = (a, b, c)

    def balance(t):
        return r * sum(x * sqrt(1 - (t * x / c) ** 2) for x in sides) - 2 * area

    sin_c = 2 * area / (a * b)
    if balance(sin_c) <= 0:
        t = brentq(balance, 0, sin_c)
        k = 2 * r * t / c
        angles = sum(asin(t * x / c) for x in sides)
        return area * (1 + k) - r * r * angles

    h = 2 * area / c
    k = brentq(lambda k: hypot(k * c, (1 - k) * h) - 2 * r, 2 * r * sin_c / c, 1)
    return area * k + 2 * r * r * asin((1 - k) * h / (2 * r))


def solve():
    n = 200
    areas = []
    for a in range(1, n // 3 + 1):
        for b in range(a, (n - a) // 2 + 1):
            for c in range(b, min(a + b, n - a - b + 1)):
                areas.append(intersection(a, b, c))
    return f"{fsum(areas):.2f}"


if __name__ == "__main__":
    print(solve())
