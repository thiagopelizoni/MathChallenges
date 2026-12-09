# Problem 862: https://projecteuler.net/problem=862

from collections import Counter
from itertools import combinations_with_replacement
from math import comb, factorial, prod


def solve(k=12):
    factorials = [factorial(i) for i in range(k + 1)]
    tails = factorials[k - 1]
    total = 0
    for digits in combinations_with_replacement(range(10), k):
        counts = Counter(digits)
        repeats = prod(factorials[c] for c in counts.values())
        valid = (k - counts[0]) * tails // repeats
        total += comb(valid, 2)
    return total


if __name__ == "__main__":
    print(solve())
