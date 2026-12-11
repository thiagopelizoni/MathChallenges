# Problem 876: https://projecteuler.net/problem=876

from sympy import Rational, divisors
from sympy.ntheory.continued_fraction import continued_fraction_iterator


def F(a, b):
    n = a * b
    total = 0
    for u in divisors(n):
        v = n // u
        if u > v:
            break

        steps = min(
            sum(continued_fraction_iterator(Rational(d, a))) for d in (u, v)
        )
        total += steps
        if u + v < a + b:
            total += steps - 1

    return total


def solve():
    return sum(F(6**k, 10**k) for k in range(1, 19))


if __name__ == "__main__":
    print(solve())
