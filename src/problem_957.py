# Problem 957: https://projecteuler.net/problem=957

from itertools import product
from math import comb, prod


def counts(bounds):
    terms = []
    for subset in product((0, 1), repeat=3):
        shift = sum(b + 1 for b, take in zip(bounds, subset) if take)
        terms.append((shift, (-1) ** sum(subset)))

    ways = []
    for t in range(sum(bounds) + 1):
        ways.append(sum(sign * comb(t - s + 2, 2) for s, sign in terms if s <= t))
    return ways


def solve():
    days = 16
    a, b = 1, 0
    for _ in range(days - 1):
        a, b = 2 * b, a + b

    lines = (a + 1) * (b + 1) ** 2 - a * b ** 2
    boxes = [(a, b, b), (b, a, b), (b, b, a)]
    triples = 0
    for shifts in product((0, 1), repeat=3):
        columns = []
        for column in zip(*boxes):
            bounds = [x - s for x, s in zip(column, shifts)]
            columns.append(counts(bounds))
        triples += (-1) ** sum(shifts) * sum(prod(row) for row in zip(*columns))

    return 3 * lines ** 2 - 2 * triples


if __name__ == "__main__":
    print(solve())
