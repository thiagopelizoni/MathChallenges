# Problem 815: https://projecteuler.net/problem=815

import numpy as np


def solve(n=60):
    previous = {}
    for unseen in range(n + 1):
        current = {}
        for singles in range(n - unseen + 1):
            for pairs in range(n - unseen - singles + 1):
                for triples in range(n - unseen - singles - pairs + 1):
                    remaining = 4 * unseen + 3 * singles + 2 * pairs + triples
                    if remaining == 0:
                        current[0, 0, 0] = np.ones(n)
                        continue

                    cdf = np.zeros(n)
                    if unseen:
                        cdf += 4 * unseen * previous[singles + 1, pairs, triples]
                    if singles:
                        cdf += 3 * singles * current[singles - 1, pairs + 1, triples]
                    if pairs:
                        cdf += 2 * pairs * current[singles, pairs - 1, triples + 1]
                    if triples:
                        cdf += triples * current[singles, pairs, triples - 1]
                    cdf /= remaining
                    cdf[:singles + pairs + triples] = 0
                    current[singles, pairs, triples] = cdf
        previous = current

    return f"{np.sum(1 - previous[0, 0, 0]):.8f}"


if __name__ == "__main__":
    print(solve())
