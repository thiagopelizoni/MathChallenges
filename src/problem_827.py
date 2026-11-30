# Problem 827: https://projecteuler.net/problem=827

from functools import cache
from math import isqrt, prod

from mpmath import iv
from sympy import divisors, factorint, sieve


@cache
def odd_divisors(n):
    return tuple(divisors(n))


def partitions(n, lower=3):
    if n == 1:
        yield ()
        return

    yield (n,)
    for d in odd_divisors(n):
        if d > isqrt(n):
            break
        if d >= lower:
            for rest in partitions(n // d, d):
                yield rest + (d,)


def smaller(candidate, best):
    if best is None:
        return True
    powers = candidate.copy()
    for p, e in best.items():
        powers[p] = powers.get(p, 0) - e
    precision = iv.dps
    try:
        while True:
            difference = sum(e * iv.ln(p) for p, e in powers.items() if e)
            if difference < 0:
                return True
            if difference >= 0:
                return False
            iv.dps *= 2
    finally:
        iv.dps = precision


def least_powers(n, residue):
    if n == 1:
        return {}
    length = sum(factorint(n).values())
    primes = []
    for p in sieve:
        if p % 4 == residue:
            primes.append(p)
            if len(primes) == length:
                break

    best = None
    for factors in partitions(n):
        exponents = [(d - 1) // 2 for d in factors]
        odd = dict(zip(primes, exponents))
        if smaller(odd, best):
            best = odd
        if residue == 3:
            even = dict(zip(primes, exponents[1:]))
            even[2] = exponents[0] + 1
            if smaller(even, best):
                best = even
    return best


def minimum(n):
    best = None
    for a in divisors(n + 1):
        if a % 2 == 0:
            continue
        b = 2 * (n + 1) // a - 1
        powers = least_powers(a, 1)
        powers.update(least_powers(b, 3))
        if smaller(powers, best):
            best = powers
    return best


def solve():
    mod = 409120391
    total = 0
    for k in range(1, 19):
        powers = minimum(10 ** k)
        total += prod(pow(p, e, mod) for p, e in powers.items()) % mod
    return total % mod


if __name__ == "__main__":
    print(solve())
