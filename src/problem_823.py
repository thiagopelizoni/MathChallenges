# Problem 823: https://projecteuler.net/problem=823

from math import isqrt

import numpy as np
from sympy import primerange


def cycle(heights):
    counts = np.bincount(heights).tolist()
    size = len(heights) - counts[0]
    expires = dict(enumerate(counts))
    mass = int(heights.sum())
    k = (isqrt(8 * mass + 1) - 1) // 2
    period = k + 1
    last_long = len(counts) - 1
    streak = 0
    births = []

    while True:
        births.append(size)
        t = len(births)
        end = t + size
        expires[end] = expires.get(end, 0) + 1
        if size > period:
            last_long = max(last_long, end)
        if k <= size <= period:
            streak += 1
        else:
            streak = 0
        if streak >= period and t >= last_long:
            return t, births[-period:]
        size += 1 - expires.pop(t, 0)


def solve():
    n = 10**4
    rounds = 10**16
    mod = 1234567891
    heights = np.zeros(n + 1, dtype=int)
    previous = []
    products = []

    for p in primerange(2, n + 1):
        power = p
        while power <= n:
            heights[power::power] += 1
            power *= p
        t, births = cycle(heights)
        assert rounds >= t
        period = len(births)
        current = []
        for age in range(period):
            born = births[(rounds - age - t - 1) % period]
            remaining = max(0, born - age)
            current.append(remaining)
            if age == len(products):
                products.append(1)
            exponent = remaining - (previous[age] if age < len(previous) else 0)
            products[age] = products[age] * pow(p, exponent, mod) % mod
        previous = current

    return sum(value for value, count in zip(products, previous) if count) % mod


if __name__ == "__main__":
    print(solve())
