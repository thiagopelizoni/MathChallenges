# Problem 914: https://projecteuler.net/problem=914

from math import gcd, isqrt


def solve(r=10**18):
    diameter = 2 * r
    peak = isqrt(r - 1 - isqrt(r * r // 2))
    best = 0

    for n, step in ((peak, -1), (peak + 1, 1)):
        while n > 0:
            remaining = diameter - n * n
            if n * n * remaining <= (best + n * n) ** 2:
                break

            m = isqrt(remaining - 1)
            if (m - n) % 2 == 0:
                m -= 1
            while n * (m - n) > best:
                if gcd(m, n) == 1:
                    best = n * (m - n)
                    break
                m -= 2
            n += step

    return best


if __name__ == "__main__":
    print(solve())
