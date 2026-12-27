# Problem 960: https://projecteuler.net/problem=960

from math import comb, factorial


def total_score(n):
    total = 0
    for k in range(1, n):
        m = n - k
        rooted_pairs = k ** (k - 1) * m ** (m - 1)
        total += comb(n, k) * rooted_pairs * min(k, m)

    return total // 2 * factorial(n - 1)


def solve():
    return total_score(100) % (10**9 + 7)


if __name__ == "__main__":
    print(solve())
