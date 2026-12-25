# Problem 944: https://projecteuler.net/problem=944

from math import isqrt

from gmpy2 import powmod


def solve():
    n = 10**14
    mod = 1234567891
    root = isqrt(n)
    containing = powmod(2, n - 1, mod)
    total = 0

    for d in range(1, root + 1):
        q = n // d
        total += d * (containing - powmod(2, n - q, mod))

    lo = root
    excluded = powmod(2, n - root, mod)
    for q in range(root, 1, -1):
        hi = n // q
        weight = (hi - lo) * (lo + hi + 1) // 2
        total += weight * (containing - excluded)
        excluded = 2 * excluded % mod
        lo = hi

    return total % mod


if __name__ == "__main__":
    print(solve())
