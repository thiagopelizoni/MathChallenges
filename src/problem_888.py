# Problem 888: https://projecteuler.net/problem=888

import numpy as np
from scipy.linalg import hadamard


def pile_counts(n):
    moves = (1, 2, 4, 9)
    sums = np.zeros((1, 1), dtype=int)
    g = np.zeros(1, dtype=int)
    half = max(moves)

    while True:
        start = len(g)
        g.resize(2 * half)
        for k in range(start, len(g)):
            seen = np.zeros(len(sums) + 1, dtype=bool)
            for d in moves:
                if d <= k:
                    seen[g[k - d]] = True
            mid = k // 2
            seen[sums[g[1:mid + 1], g[k - mid:k][::-1]]] = True
            g[k] = seen.argmin()
            if g[k] == len(sums):
                other = sums + len(sums)
                sums = np.block([[sums, other], [other, sums]])

        if n < len(g):
            return np.bincount(g[1:n + 1], minlength=len(sums))

        for i in range(half - 1, 0, -1):
            if g[i] == g[half] and np.array_equal(g[i:i + half], g[half:]):
                period = half - i
                cycles, rest = divmod(n - i + 1, period)
                counts = np.bincount(g[1:i + rest], minlength=len(sums))
                return counts + cycles * np.bincount(g[i:half], minlength=len(sums))
        half *= 2


def solve():
    n, m = 12491249, 1249
    mod = 912491249
    counts = pile_counts(n)
    total = 0
    for diff in hadamard(len(counts)) @ counts:
        diff = int(diff)
        a, b = 0, 1
        for k in range(1, m + 1):
            c = diff * b + (n + k - 2) * a
            a, b = b, c * pow(k, -1, mod) % mod
        total += b
    return total * pow(len(counts), -1, mod) % mod


if __name__ == "__main__":
    print(solve())
