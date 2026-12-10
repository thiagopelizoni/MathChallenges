# Problem 867: https://projecteuler.net/problem=867
from collections import defaultdict
from functools import cache


def solve(n=10):
    mod = 10**9 + 7

    def packings(rows):
        centers = [(x, y) for y, row in enumerate(rows) for x in row]
        points = set(centers)
        counts = {frozenset(): 1}
        for x, y in centers:
            point = (x, y)
            ahead = points.intersection(((x + 1, y), (x, y + 1), (x - 1, y + 1)))
            next_counts = defaultdict(int)
            for blocked, count in counts.items():
                if point in blocked:
                    next_counts[blocked.difference((point,))] += count
                else:
                    next_counts[blocked] += count
                    next_counts[blocked.union(ahead)] += count
            counts = next_counts
        return counts[frozenset()] % mod

    @cache
    def hexagon(side):
        rows = []
        for y in range(1, 2 * side):
            left = max(-side, -y)
            right = min(side, 2 * side - y)
            rows.append(range(left + 1, right))
        return packings(rows)

    @cache
    def trapezoid(base, depth):
        return packings(range(1, base - y) for y in range(1, depth))

    @cache
    def strips(a, b):
        if a == 0:
            return hexagon(b)
        total = 0
        for depth in range(1, b + 1):
            remaining = b - depth
            inner = strips(remaining, a)
            if a == remaining == 1:
                inner += 1
            total += pow(trapezoid(b, depth), 6, mod) * inner
        return total % mod

    return (2 * strips(n, n) + (n == 1)) % mod


if __name__ == "__main__":
    print(solve())
