# Problem 918: https://projecteuler.net/problem=918

from functools import cache


@cache
def a(n):
    if n == 1:
        return 1

    k, r = divmod(n, 2)
    if r:
        return a(k) - 3 * a(k + 1)
    return 2 * a(k)


def solve():
    n = 10**12
    return 4 - a(n // 2)


if __name__ == "__main__":
    print(solve())
