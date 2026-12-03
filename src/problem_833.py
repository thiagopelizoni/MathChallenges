# Problem 833: https://projecteuler.net/problem=833

from bisect import bisect_right
from itertools import count
from math import gcd

from sympy import Symbol, chebyshevu, integer_nthroot, summation


def product_root(k, i, j):
    x = 2 * k + 1
    return k * (k + 1) * chebyshevu(i - 1, x) * chebyshevu(j - 1, x) / 2


def triangle_sum(limit):
    k = Symbol("k", integer=True)
    total = 0
    for j in count(2):
        if product_root(1, 1, j) > limit:
            break
        for i in range(1, j):
            if product_root(1, i, j) > limit:
                break
            if gcd(i, j) != 1:
                continue
            degree = i + j
            upper, _ = integer_nthroot(limit, degree)
            last = bisect_right(range(1, upper + 1), limit, key=lambda m: product_root(m, i, j))
            if last <= degree:
                total += sum(product_root(m, i, j) for m in range(1, last + 1))
            else:
                polynomial = product_root(k, i, j).expand()
                total += summation(polynomial, (k, 1, last))
    return int(total)


def solve():
    return triangle_sum(10**35) % 136101521


if __name__ == "__main__":
    print(solve())
