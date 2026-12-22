# Problem 935: https://projecteuler.net/problem=935

from functools import cache
from itertools import accumulate, islice
from math import isqrt

from sympy import sieve


def solve():
    n = 10**8
    limit = isqrt(n + 1)
    mu = sieve.mobiusrange(1, limit + 1)
    prefix = list(accumulate(islice(mu, 0, None, 2), initial=0))

    @cache
    def odd_mertens(x):
        if x <= limit:
            return prefix[(x + 1) // 2]

        total = 1
        j = 3
        while j <= x:
            q = x // j
            count = (x // q - j) // 2 + 1
            total -= count * odd_mertens(q)
            j += 2 * count
        return total

    ans = 0
    for repeats in (4, 2, 1):
        bound = n // repeats + 1
        d = 1
        while d <= bound:
            m = bound // d
            end = bound // m
            weight = odd_mertens(end) - odd_mertens(d - 1)
            if repeats == 4:
                pairs = m * m // 4
            else:
                t = (m - 1) // 2
                multiples = t * t // 4
                if repeats == 2:
                    pairs = t * (t + 1) // 2 - multiples
                else:
                    pairs = multiples
            ans += weight * pairs
            d = end + 1
    return ans


if __name__ == "__main__":
    print(solve())
