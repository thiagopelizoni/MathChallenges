# Problem 959: https://projecteuler.net/problem=959

from fractions import Fraction
from itertools import count
from math import comb


def solve():
    a, b = 89, 97
    n = a + b
    q = Fraction(n**n, 2**n * a**a * b**b)
    visits = 1

    for k in count(1):
        term = Fraction(comb(n * k, a * k), 2 ** (n * k))
        visits += term
        tail = term * q / (1 - q)
        upper = f"{1 / visits:.9f}"
        if f"{1 / (visits + tail):.9f}" == upper:
            return upper


if __name__ == "__main__":
    print(solve())
