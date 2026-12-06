# Problem 847: https://projecteuler.net/problem=847
from functools import cache
from math import comb


@cache
def missed(capacity, n):
    half = capacity // 2
    if capacity == 1 or n <= half:
        return 0

    count = 3 * missed(half, n - half)
    slack = 2 * n - 3 * (half + 1)
    for odd in range(slack % 2, min(3, slack) + 1, 2):
        count += comb(3, odd) * comb((slack - odd) // 2 + 3, 3)
    return count


def solve(n=int("1" * 19)):
    triples = comb(n + 3, 3)
    total = 0
    capacity = 1
    while capacity < 2 * n:
        limit = min(n, capacity)
        total += triples - comb(limit + 3, 3) + missed(capacity, limit)
        capacity *= 2
    return total % 1_000_000_007


if __name__ == "__main__":
    print(solve())
