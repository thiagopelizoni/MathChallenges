# Problem 895: https://projecteuler.net/problem=895

import numpy as np


def triangle(n):
    return n * (n + 1) // 2


def solve():
    m = 9898
    mod = 989898989
    depths = np.arange(1, m, dtype=np.int64)
    twos = np.array([pow(2, i, mod) for i in range(m - 1)], dtype=np.int64)

    total = triangle(m - 1)
    total += (2 * triangle(m - 1 - depths) * twos % mod).sum()

    end_zero = np.zeros(m, dtype=np.int64)
    end_zero[0] = 1
    for s in range(1, m - 1):
        carry = (s + 1) % 2
        r = depths[s:]
        room = m - 1 - r
        gap = r - s
        excess = np.maximum(0, room - gap + carry)
        both = (room + 1) ** 2 - triangle(excess)
        one = triangle(room + 1 - carry)
        ways = ((both + 2 * one) * twos[:len(r)] % mod).sum() % mod
        total = (total + ways * end_zero[(s + 1) // 2]) % mod

        row = end_zero[:s + 1]
        row[:] = (3 * row + row[::-1]) % mod

    return int(6 * total % mod)


if __name__ == "__main__":
    print(solve())
