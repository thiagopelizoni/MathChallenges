# Problem 886: https://projecteuler.net/problem=886

from itertools import product
from math import factorial, gcd, prod

import numpy as np


def groups(numbers, opposite):
    classes = {}
    for x in numbers:
        neighbors = tuple(y for y in opposite if gcd(x, y) == 1)
        classes.setdefault(neighbors, []).append(x)

    reps = [group[0] for group in classes.values()]
    sizes = [len(group) for group in classes.values()]
    layers = [[] for _ in range(len(numbers) + 1)]
    for counts in product(*(range(s + 1) for s in sizes)):
        layers[sum(counts)].append(counts)
    return reps, sizes, layers


def solve(n=34):
    mod = 83_456_729
    evens = range(2, n + 1, 2)
    odds = range(3, n + 1, 2)
    even = groups(evens, odds)
    odd = groups(odds, evens)

    dp = np.ones((1, 1, 1), dtype=np.int64)
    last = [1]
    for step in range(n - 1):
        reps, _, layers = even if step % 2 == 0 else odd
        k = step // 2
        index = {counts: i for i, counts in enumerate(layers[k])}
        nxt = np.zeros((len(reps), len(layers[k + 1]), dp.shape[1]), dtype=np.int64)

        for i, x in enumerate(reps):
            src = []
            dst = []
            for j, counts in enumerate(layers[k + 1]):
                if counts[i]:
                    prev = list(counts)
                    prev[i] -= 1
                    src.append(index[tuple(prev)])
                    dst.append(j)

            ways = sum(dp[j] for j, y in enumerate(last) if gcd(x, y) == 1)
            nxt[i, dst] = ways.T[src] % mod

        dp = nxt
        last = reps

    labels = prod(factorial(s) for s in even[1] + odd[1])
    return int(dp.sum()) * labels % mod


if __name__ == "__main__":
    print(solve())
