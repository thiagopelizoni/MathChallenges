# Problem 928: https://projecteuler.net/problem=928

from functools import cache
from itertools import product
from math import comb

import numpy as np


def solve():
    target = 15
    split = target // 2
    high = [min(r, 10) for r in range(split + 1, 14)]
    ways = [comb(4, n) for n in range(5)]

    @cache
    def finish(values, diff, length, copies):
        run = length * copies if length >= 3 else 0
        if not values:
            return int(diff == run)
        if diff + 4 * sum(v for v in values if v > 0) < run:
            return 0

        v, rest = values[0], values[1:]
        total = finish(rest, diff - run, 0, 1)
        for n in range(1, 5):
            gain = n * v - 2 * comb(n, 2)
            total += ways[n] * finish(rest, diff + gain, length + 1, copies * n)
        return total

    total = 0
    for hand in product(range(5), repeat=split):
        sums = np.zeros(target + 1, dtype=int)
        sums[0] = 1
        diff = length = 0
        weight = copies = 1
        for r, n in enumerate(hand, 1):
            if n == 0:
                if length >= 3:
                    diff -= length * copies
                length, copies = 0, 1
                continue

            weight *= ways[n]
            diff += n * r - 2 * comb(n, 2)
            length += 1
            copies *= n
            for _ in range(n):
                sums[r:] += sums[:-r]

        diff -= 2 * int(sums[target])
        values = tuple(v - 2 * int(sums[target - v]) for v in high)
        total += weight * finish(values, diff, length, copies)

    return total - 1


if __name__ == "__main__":
    print(solve())
