# Problem 947: https://projecteuler.net/problem=947

from math import lcm

from gmpy2 import kronecker, lucasu_mod
from sympy import factorint, sieve


def is_period(n, q):
    return lucasu_mod(1, -1, n, q) == 0 and lucasu_mod(1, -1, n + 1, q) == 1


def primitive_periods(p, limit):
    split = kronecker(5, p) == 1
    q = p
    while q <= limit:
        d = q // p
        count = q * q - d * d
        if p == 5:
            t = (p - 1) * q
            short = (p - 1) * d * d
            yield q, t // p, short
            count -= short
        else:
            t = d * (p - 1 if split else 2 * (p + 1))
            for r in factorint(t):
                while t % r == 0 and is_period(t // r, q):
                    t //= r

            if split and t % 4 == 2:
                short = q - d
                yield q, t // 2, short
                count -= short

        yield q, t, count
        q *= p


def solve():
    limit = 10**6
    primes = list(sieve.primerange(limit + 1))
    periods = [list(primitive_periods(p, limit)) for p in primes]

    def total(m, start, period):
        s = m * period**2
        for i in range(start, len(primes)):
            if primes[i] > m:
                break
            for q, t, count in periods[i]:
                if q > m:
                    break
                s += count * total(m // q, i + 1, lcm(period, t))
        return s

    return total(limit, 0, 1) % 999_999_893


if __name__ == "__main__":
    print(solve())
