# Problem 826: https://projecteuler.net/problem=826

from statistics import fmean

from sympy import sieve


def solve():
    lengths = []
    for n in sieve.primerange(3, 1_000_000):
        painted = (2 + (n - 3) * 7 / 18) / (n + 1)
        lengths.append(painted)
    return f"{fmean(lengths):.10f}"


if __name__ == "__main__":
    print(solve())
