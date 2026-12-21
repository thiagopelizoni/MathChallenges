# Problem 929: https://projecteuler.net/problem=929

from math import isqrt

import numpy as np


def solve():
    n = 10**5
    mod = 1111124111

    weights = np.zeros(n + 1, dtype=np.int64)
    a, b = 0, 1
    for k in range(1, n + 1):
        weights[k::k] += b
        a, b = b, (a - b) % mod

    base = isqrt(mod) + 1
    high, low = np.divmod(weights[:0:-1] % mod, base)
    f = np.empty(n + 1, dtype=np.int64)
    f[0] = 1
    for i in range(1, n + 1):
        q = int(high[-i:] @ f[:i])
        r = int(low[-i:] @ f[:i])
        f[i] = (q * base + r) % mod
    return int(f[n])


if __name__ == "__main__":
    print(solve())
