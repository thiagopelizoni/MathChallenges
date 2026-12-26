# Problem 954: https://projecteuler.net/problem=954

from collections import Counter
from itertools import combinations_with_replacement

import numpy as np


def count(length):
    lead = pow(10, length - 1, 7)
    places = Counter(pow(10, i, 7) for i in range(length - 1))
    groups = {}
    paths = np.empty((1, 0), dtype=int)

    for w, size in places.items():
        digits = np.array(list(combinations_with_replacement(range(7), size)))
        ok = np.ones((len(paths), len(digits)), dtype=bool)
        for i, (v, prev) in enumerate(groups.items()):
            allowed = np.ones((len(prev), len(digits)), dtype=bool)
            for x in prev.T:
                for y in digits.T:
                    allowed *= (x[:, None] - y) * (v - w) % 7 != 1
            ok *= allowed[paths[:, i]]

        rows, choices = ok.nonzero()
        paths = np.column_stack((paths[rows], choices))
        groups[w] = digits

    first = np.ones(len(paths), dtype=int)
    for i, (w, digits) in enumerate(groups.items()):
        first -= w * digits.sum(axis=1)[paths[:, i]]
    first = first * pow(lead, -1, 7) % 7

    total = 0
    for r in range(1, 7):
        residues = np.arange(10) * pow(r, -1, 7) % 7
        freq = np.bincount(residues)
        ways = freq[first] - (first == 0)
        for i, (w, digits) in enumerate(groups.items()):
            block = digits[paths[:, i]]
            if w != lead:
                forbidden = (first - pow(lead - w, -1, 7)) % 7
            for x in block.T:
                if w == lead:
                    ways *= freq[x]
                else:
                    ways *= np.where(x == forbidden, x == 0, freq[x])
            if block.shape[1] == 2:
                ways *= np.where(block[:, 0] == block[:, 1], 1, 2)
        total += ways.sum()
    return int(total)


def solve():
    return sum(count(length) for length in range(1, 13 + 1))


if __name__ == "__main__":
    print(solve())
