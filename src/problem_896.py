# Problem 896: https://projecteuler.net/problem=896

from heapq import heappop, heappush
from math import lcm

import numpy as np
from scipy.optimize import linear_sum_assignment
from sympy import factorint


def solve():
    n = 36
    positions = np.arange(1, n + 1)
    periods = [1]
    for p, e in sorted(factorint(lcm(*positions)).items()):
        periods.append(periods[-1] * p**e)

    divisors = [np.gcd(positions[:, None], m) for m in periods]
    heap = [(1, 0)]
    remaining = n
    while heap:
        start, level = heappop(heap)
        remainders = (start + positions - 1) % divisors[level]
        match = linear_sum_assignment(remainders)
        if remainders[match].any():
            continue

        if level + 1 == len(periods):
            remaining -= 1
            if remaining == 0:
                return start
            continue

        for s in range(start, periods[level + 1] + 1, periods[level]):
            heappush(heap, (s, level + 1))


if __name__ == "__main__":
    print(solve())
