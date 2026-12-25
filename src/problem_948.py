# Problem 948: https://projecteuler.net/problem=948

from math import comb


def solve():
    n = 60
    m = n - 2
    k = m // 2
    prefixes = comb(m, k)
    balanced = prefixes - comb(m, k + 1)
    return 2**n - 4 * prefixes + balanced


if __name__ == "__main__":
    print(solve())
