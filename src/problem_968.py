# Problem 968: https://projecteuler.net/problem=968

from itertools import combinations
from math import gcd


MOD = 10**9 + 7


def weighted_sum(bases, bounds):
    if not bases:
        return 1

    *rest, q = bases
    total = 0
    for row, limit in bounds.items():
        *pivot, sign = row
        if not sign:
            continue

        reduced = {}
        for other, c in bounds.items():
            k = sign * other[-1]
            c -= k * limit
            if k == 1 and other < row:
                c -= 1

            v = tuple(x - k * y for x, y in zip(other[:-1], pivot))
            d = gcd(*v)
            if not d:
                if c < 0:
                    break
                continue
            if d > 1:
                v = tuple(x // d for x in v)
                c //= d
            reduced[v] = min(c, reduced.get(v, c))
        else:
            weights = [p * pow(q, -sign * x, MOD) % MOD for p, x in zip(rest, pivot)]
            exponent = limit + 1 if sign > 0 else -limit
            total += sign * pow(q, exponent, MOD) * weighted_sum(weights, reduced)

    return total * pow(q - 1, -1, MOD) % MOD


def P(limits):
    bases = (2, 3, 5, 7, 11)
    n = len(bases)
    bounds = {}
    for i in range(n):
        row = [0] * n
        row[i] = -1
        bounds[tuple(row)] = 0
    for (i, j), limit in zip(combinations(range(n), 2), limits):
        row = [0] * n
        row[i] = row[j] = 1
        bounds[tuple(row)] = limit
    return weighted_sum(bases, bounds)


def solve():
    a = [1, 7]
    for _ in range(2, 10 * 100):
        a.append((7 * a[-1] + a[-2] ** 2) % MOD)
    return sum(P(a[i:i + 10]) for i in range(0, len(a), 10)) % MOD


if __name__ == "__main__":
    print(solve())
