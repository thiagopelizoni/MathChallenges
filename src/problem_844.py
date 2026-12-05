# Problem 844: https://projecteuler.net/problem=844

from bisect import bisect_right
from math import isqrt, prod

from sympy import Symbol, summation


def markov_sum(k_max, n):
    total = k_max - 2
    cutoff = min(k_max, isqrt(isqrt(n)) + 1)
    for k in range(3, cutoff + 1):
        seen = set()
        stack = [(k - 1,)]
        while stack:
            xs = stack.pop()
            if xs[-1] > n:
                continue
            seen.add(xs[-1])
            p = k * prod(xs)
            if len(xs) < k:
                stack.append(xs + (p - 1,))
            for i, x in enumerate(xs[:-1]):
                stack.append(xs[:i] + xs[i + 1:] + (p // x - x,))
        total += sum(seen)

    ks = range(cutoff + 1, k_max + 1)
    k = Symbol("k")
    a, b = 1, k - 1
    for _ in range(3):
        end = cutoff + bisect_right(ks, n, key=lambda j: b.subs(k, j))
        if end == cutoff:
            break
        total += int(summation(b, (k, cutoff + 1, end)))
        a, b = b, k * b - a
    return total


def solve():
    return markov_sum(10**18, 10**18) % 1_405_695_061


if __name__ == "__main__":
    print(solve())
