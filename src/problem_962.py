# Problem 962: https://projecteuler.net/problem=962

from itertools import count
from math import gcd, isqrt

from sympy.ntheory.factor_ import core


def solve():
    limit = 1_000_000
    sf = [0] + [core(n) for n in range(1, limit // 6 + 1)]
    total = 0

    for x in range(1, len(sf)):
        for y in count(x):
            s_max = limit // (x + y)
            d_max = s_max * x // (x + 2 * y)
            q = sf[x] * y
            if d_max * s_max < q:
                break
            if gcd(x, y) != 1:
                continue

            step = gcd(q, 2)
            for d in range(step, d_max + 1, step):
                h = gcd(d, q)
                base = q // h * sf[d // h]
                if base > s_max:
                    continue

                lo = isqrt((d * (x + 2 * y) - 1) // (base * x))
                hi = isqrt(s_max // base)
                if base % 2:
                    parity = d % 2
                    total += (hi + parity) // 2 - (lo + parity) // 2
                else:
                    total += hi - lo

    return total


if __name__ == "__main__":
    print(solve())
