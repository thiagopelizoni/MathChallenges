# Problem 831: https://projecteuler.net/problem=831
from math import comb

from gmpy2 import mpz
from numpy import array, convolve


def scaled_g(m):
    d, step = 5, 6
    b = step + 1
    kmax = min(m, d)
    tail = [comb(step + k, k + 1) for k in range(1, d + 1)]
    coeffs = array([1] * (d + 1), dtype=object)
    total = b**kmax

    for k in range(1, kmax + 1):
        degree = d - k
        coeffs = convolve(coeffs, tail)[: degree + 1]
        total += comb(m, k) * b ** (kmax - k) * coeffs[degree]
    return total


def solve():
    return mpz(scaled_g(142857)).digits(7)[:10]


if __name__ == "__main__":
    print(solve())
