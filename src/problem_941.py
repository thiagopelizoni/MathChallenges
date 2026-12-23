# Problem 941: https://projecteuler.net/problem=941

import numpy as np


def lock_order(a, n):
    limit = 10**n
    stride = 2 * n
    keys = a * stride
    rotation = a
    for i in range(1, n):
        rotation = rotation // 10 + rotation % 10 * (limit // 10)
        np.minimum(keys, rotation * stride + i, out=keys)

    smallest = keys // stride
    for q in range(1, n + 1):
        scale = 10**q
        start = limit - limit // scale
        idx = np.flatnonzero(a >= start)
        prefix = (a[idx] - start) * scale
        crossing = prefix + scale - 1 == smallest[idx]
        keys[idx[crossing]] = (prefix[crossing] * stride - q) % (limit * stride)

    return np.argsort(keys)


def solve():
    n = 12
    count = 10**7
    limit = 10**n
    mod = 1_234_567_891

    a = np.empty(count, dtype=np.int64)
    x = 0
    for i in range(count):
        x = (920461 * x + 800217387569) % limit
        a[i] = x

    ordered = a[lock_order(a, n)] % mod
    ranks = np.arange(1, count + 1, dtype=np.int64)
    return int((ordered * ranks % mod).sum() % mod)


if __name__ == "__main__":
    print(solve())
