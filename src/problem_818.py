# Problem 818: https://projecteuler.net/problem=818

from collections import defaultdict
from itertools import combinations, product
from math import comb


def solve(hand=12):
    cards = list(product(range(3), repeat=4))
    lines = []
    directions = []
    for a, b in combinations(cards, 2):
        c = tuple((-x - y) % 3 for x, y in zip(a, b))
        if b < c:
            lines.append(frozenset((a, b, c)))
            directions.append(tuple((y - x) % 3 for x, y in zip(a, b)))

    first = lines[0]
    groups = defaultdict(list)
    for line, direction in zip(lines, directions):
        parallel = direction == directions[0]
        groups[len(first.intersection(line)), parallel].append(line)

    total = 0
    ways = [comb(len(cards) - size, len(cards) - hand) for size in range(4 * 3 + 1)]
    for group in groups.values():
        pair = first.union(group[0])
        subtotal = 0
        for third in lines:
            triple = pair.union(third)
            for fourth in lines:
                subtotal += ways[len(triple.union(fourth))]
        total += len(group) * subtotal
    return len(lines) * total


if __name__ == "__main__":
    print(solve())
