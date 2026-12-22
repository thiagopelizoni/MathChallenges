# Problem 936: https://projecteuler.net/problem=936

from math import comb, prod

from sympy.utilities.iterables import partitions


def solve():
    limit = 50
    half = limit // 2
    branches = [[0] * limit for _ in range(half + 1)]
    total = [0] * (half + 1)
    branches[1][1] = total[1] = 1

    def ways(degree, parts):
        return prod(
            comb(total[s] - branches[s][degree] + m - 1, m)
            for s, m in parts.items()
        )

    two_centroids = 0
    for n in range(2, half + 1):
        for children, parts in partitions(n - 1, size=True):
            d = children + 1
            branches[n][d] += ways(d, parts)
        total[n] = sum(branches[n])
        two_centroids += comb(total[n], 2) - sum(comb(c, 2) for c in branches[n])

    one_centroid = 0
    for n in range(3, limit + 1):
        for d, parts in partitions(n - 1, k=(n - 1) // 2, size=True):
            one_centroid += ways(d, parts)

    return one_centroid + two_centroids


if __name__ == "__main__":
    print(solve())
