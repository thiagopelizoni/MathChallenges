# Problem 930: https://projecteuler.net/problem=930

from collections import Counter
from itertools import combinations_with_replacement
from math import cos, factorial, fsum, prod, tau


def expected_moves(n, m):
    gaps = [1 - cos(tau * k / n) for k in range(n)]
    permutations = factorial(m)
    terms = []
    for mode in combinations_with_replacement(range(n), m):
        s = sum(mode)
        if not s or s % n:
            continue
        counts = Counter(mode)
        weight = permutations // prod(factorial(c) for c in counts.values())
        terms.append(weight * m / fsum(gaps[k] for k in mode))
    return fsum(terms)


def solve():
    total = fsum(expected_moves(n, m) for n in range(2, 13) for m in range(2, 13))
    return f"{total:.12e}".replace("e+", "e")


if __name__ == "__main__":
    print(solve())
