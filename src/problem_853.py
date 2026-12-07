# Problem 853: https://projecteuler.net/problem=853

from math import gcd

from sympy import divisors, fibonacci, primefactors


def period_gcd(k):
    return gcd(fibonacci(k), fibonacci(k + 1) - 1)


def solve():
    period = 120
    limit = 1_000_000_000
    candidates = divisors(period_gcd(period))
    shorter = [period_gcd(period // p) for p in primefactors(period)]
    return sum(n for n in candidates if n < limit and all(g % n for g in shorter))


if __name__ == "__main__":
    print(solve())
