# Problem 837: https://projecteuler.net/problem=837

import numpy as np
from sympy import divisors


def solve(m=123456789, n=987654321):
    mod = 1234567891
    if (m + n) % 2:
        return 0
    k = (m + n) // 2
    m = min(m, n)
    if m == 0:
        return 1

    width = max(d for d in divisors(m) if d * d <= m)
    j = np.arange(0, m, width, dtype=np.int64)
    prefix = np.ones_like(j)
    factorials = np.ones_like(j)
    sums = np.zeros_like(j)
    for _ in range(width):
        j += 1
        forward = (k - j + 1) * (m - j + 1) % mod
        backward = (k - m + j) * j % mod
        prefix = prefix * forward % mod
        eligible = (2 * j - m) % 3 == 0
        sums = (sums * backward + np.where(eligible, prefix, 0)) % mod
        factorials = factorials * j % mod

    total = int(m % 3 == 0)
    left = factorial = 1
    for forward, backward, subtotal, part in zip(prefix, reversed(prefix), sums, factorials):
        total = (total * int(backward) + left * int(subtotal)) % mod
        left = left * int(forward) % mod
        factorial = factorial * int(part) % mod
    return total * pow(factorial, -2, mod) % mod


if __name__ == "__main__":
    print(solve())
