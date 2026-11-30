# Problem 825: https://projecteuler.net/problem=825

from math import fsum, sqrt

from scipy.special import digamma


def solve():
    limit = 10**14
    r = sqrt(3) - 2
    terms = []
    n = 2
    while power := r**n:
        slope = (1 - r) * (r - power**2)
        boundary = r * (1 + power**2)
        terms.append((slope + (1 + r**2) * power) / (n * slope - boundary))
        n += 1

    shift = 1 / (1 - r)
    tail = digamma(limit + 1 - shift) - digamma(n - shift)
    return f"{fsum(terms) + tail:.8f}"


if __name__ == "__main__":
    print(solve())
