# Problem 894: https://projecteuler.net/problem=894

from math import asin, atan, sqrt, tau, ulp

from scipy.optimize import brentq


def turn(a, b):
    d = sqrt((1 + a) * (1 + b))
    return 2 * (asin(1 / d) - asin(sqrt(a * b) / d))


def gap(a, b, c):
    s = a + b + c
    h = sqrt(a * b * c / s)
    return s * h - sum(r**2 * atan(h / r) for r in (a, b, c))


def solve():
    def winding(r):
        return 7 * turn(r**7, r**8) + turn(r, r**8) - tau

    r = brentq(winding, 0, 1, xtol=ulp(1.0))
    area = gap(1, r, r**8) + gap(1, r**7, r**8)
    return f"{area / (1 - r**2):.10f}"


if __name__ == "__main__":
    print(solve())
