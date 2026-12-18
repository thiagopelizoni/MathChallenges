# Problem 913: https://projecteuler.net/problem=913

from collections import Counter
from math import lcm

from sympy import factorint, n_order, totient


def swaps(n, m):
    mod = n * m - 1
    periods = Counter({1: 1})
    for p, e in factorint(mod).items():
        local = Counter({1: 1})
        for i in range(1, e + 1):
            q = p**i
            local[n_order(n, q)] += int(totient(q))

        combined = Counter()
        for a, x in periods.items():
            for b, y in local.items():
                combined[lcm(a, b)] += x * y
        periods = combined

    return mod - sum(count // length for length, count in periods.items())


def solve():
    return sum(swaps(n**4, m**4) for n in range(2, 101) for m in range(n, 101))


if __name__ == "__main__":
    print(solve())
