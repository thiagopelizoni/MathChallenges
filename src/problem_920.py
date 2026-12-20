# Problem 920: https://projecteuler.net/problem=920

from itertools import count
from math import prod

from sympy import factorint, sieve


def patterns(limit, exps=()):
    yield exps
    p = sieve[len(exps) + 1]
    for e in count(1):
        if limit < p or (exps and e > exps[-1]):
            break
        limit //= p
        yield from patterns(limit, exps + (e,))


def solve():
    limit = 10**16
    best = {}
    for exps in patterns(limit):
        k = prod(e + 1 for e in exps)
        need = factorint(k)
        if len(need) > len(exps):
            continue

        for p in sieve:
            if len(need) == len(exps):
                break
            need.setdefault(p, 1)

        x = 1
        for e in reversed(exps):
            p = max((q for q in need if need[q] <= e), default=None)
            if p is None:
                break
            x *= p**e
            del need[p]
        else:
            if x < best.get(k, limit + 1):
                best[k] = x

    return sum(best.values())


if __name__ == "__main__":
    print(solve())
