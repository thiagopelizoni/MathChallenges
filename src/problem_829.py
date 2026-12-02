# Problem 829: https://projecteuler.net/problem=829
from bisect import bisect_right
from functools import cache
from heapq import heappop, heappush
from math import prod

from sympy import divisors, sieve


@cache
def shape(n):
    factors = divisors(n)
    if len(factors) == 2:
        return ()
    a = factors[(len(factors) - 1) // 2]
    return shape(a), shape(n // a)


@cache
def factors(n):
    return divisors(n)


def closest_pair(a, b):
    right = factors(b)
    for d in factors(a):
        i = bisect_right(right, d)
        if i < len(right) and a * right[i] < b * d:
            return False
    return True


@cache
def sequence(tree):
    return [], products(tree)


def term(tree, i):
    if not tree:
        return sieve[i + 1]
    values, source = sequence(tree)
    while len(values) <= i:
        values.append(next(source))
    return values[i]


def products(tree):
    left, right = tree
    heap = []
    i = j = 0
    a = term(left, i)
    first = term(right, j)
    while True:
        while not heap or a * max(a, first) <= heap[0][0]:
            while term(right, j) < a:
                j += 1
            heappush(heap, (a * term(right, j), a, j))
            i += 1
            a = term(left, i)

        n, x, k = heappop(heap)
        if closest_pair(x, n // x):
            yield n
        k += 1
        heappush(heap, (x * term(right, k), x, k))


def solve():
    total = 0
    for n in range(2, 32):
        tree = shape(prod(range(n, 1, -2)))
        total += term(tree, 0)
    return total


if __name__ == "__main__":
    print(solve())
