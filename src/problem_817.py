# Problem 817: https://projecteuler.net/problem=817

from math import isqrt

from sympy import sqrt_mod


def solve():
    p = 10**9 + 7
    count = 10**5
    first = p - count
    minima = {}

    for digit in range(first, p):
        root = sqrt_mod(digit, p)
        if root is not None:
            minima[digit] = root

    for block in range(first):
        start = block * p**2 + first * p
        stop = (block + 1) * p**2
        for m in range(isqrt(start - 1) + 1, isqrt(stop - 1) + 1):
            digit = m**2 // p % p
            minima.setdefault(digit, m)
        if len(minima) == count:
            return sum(minima.values())

    raise ArithmeticError("Search reached the first possible three-digit match")


if __name__ == "__main__":
    print(solve())
