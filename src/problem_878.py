# Problem 878: https://projecteuler.net/problem=878

import numpy as np


def count(n, m):
    bits = (m.bit_length() + 1) // 2
    limit = 1 << bits
    size = min(limit, n + 1)
    a, b = np.indices((size, size), dtype=np.int64)
    k = np.zeros_like(a)

    for i in range(bits):
        bit = 1 << i
        k ^= ((a ^ b) & bit) << i
        k ^= np.where(a & bit, b << (i + 1), 0)

    valid = k <= m
    total = np.count_nonzero(valid & (a <= b))
    edge = valid & (b >= limit // 2)
    a, b = a[edge], b[edge]

    while b.size:
        a, b = b, a ^ (b << 1)
        keep = b <= n
        a, b = a[keep], b[keep]
        total += b.size

    return total


def solve():
    return count(10**17, 1_000_000)


if __name__ == "__main__":
    print(solve())
