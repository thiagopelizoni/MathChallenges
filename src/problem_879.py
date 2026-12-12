# Problem 879: https://projecteuler.net/problem=879

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd


def solve():
    spots = frozenset(product(range(4), repeat=2))
    between = {}
    for a, b in permutations(spots, 2):
        x, y = a
        dx, dy = b[0] - x, b[1] - y
        steps = gcd(dx, dy)
        between[a, b] = {
            (x + k * dx // steps, y + k * dy // steps)
            for k in range(1, steps)
        }

    dp = {frozenset([p]): Counter({p: 1}) for p in spots}
    total = 0
    for _ in range(1, len(spots)):
        nxt = defaultdict(Counter)
        for used, ends in dp.items():
            for b in spots - used:
                count = sum(n for a, n in ends.items() if between[a, b] <= used)
                if count:
                    nxt[used.union([b])][b] = count
                    total += count
        dp = nxt
    return total


if __name__ == "__main__":
    print(solve())
