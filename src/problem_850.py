# Problem 850: https://projecteuler.net/problem=850
from collections import defaultdict
from math import isqrt, prod

from sympy import sieve


def roots(p, e, k):
    return p ** (e - (e + k - 1) // k)


def solve(n=33557799775533):
    primes = list(sieve.primerange(isqrt(n) + 1))
    groups = defaultdict(int)

    def collect(limit, start, large_powers, weight):
        groups[large_powers] += weight * limit
        for j in range(start, len(primes)):
            p = primes[j]
            rest = limit // (p * p)
            if not rest:
                break
            e = 2
            while rest:
                if e <= 3:
                    collect(rest, j + 1, large_powers, weight * (p - 1) * p ** (e - 2))
                else:
                    collect(rest, j + 1, large_powers + ((p, e),), weight)
                rest //= p
                e += 1

    collect(n, 0, (), 1)
    odds = (n + 1) // 2
    twice_sum = odds * (n * (n + 1) // 2) - n
    for powers, weight in groups.items():
        cutoff = max((e for p, e in powers), default=3)
        stable = prod((p - 1) * p ** (e - 2) for p, e in powers)
        count = (odds - cutoff // 2) * stable
        for k in range(3, cutoff, 2):
            count += prod(roots(p, e, k) - roots(p, e - 1, k) for p, e in powers)
        twice_sum -= weight * count
    return twice_sum // 2 % 977676779


if __name__ == "__main__":
    print(solve())
