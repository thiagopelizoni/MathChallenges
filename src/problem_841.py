# Problem 841: https://projecteuler.net/problem=841

from math import fsum, pi, tan

from sympy import fibonacci


def area(p, q):
    step = pi / p
    u = tan(step)
    u2 = u * u
    odd = q % 2

    def pairs():
        for j in range(1 + odd, q, 2):
            t = tan(j * step)
            t2 = t * t
            yield 2 * t * (1 + t2) * u2 / (1 - t2 * u2)

    first = u if odd else 0
    return p * (first + fsum(pairs()))


def solve():
    total = fsum(
        area(int(fibonacci(n + 1)), int(fibonacci(n - 1)))
        for n in range(3, 34 + 1)
    )
    return f"{total:.10f}"


if __name__ == "__main__":
    print(solve())
