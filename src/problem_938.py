# Problem 938: https://projecteuler.net/problem=938

import numpy as np


def probability(red, black):
    if red % 2:
        return 0.0

    pairs = red // 2
    p = np.zeros(pairs + 1)
    p[0] = 1

    for total in range(2, pairs + black + 1):
        start = max(1, total - black)
        stop = min(pairs + 1, total)
        i = np.arange(start, stop)
        rr = (2 * i - 1) * p[start - 1:stop - 1]
        rb = 2 * (total - i) * p[start:stop]
        p[start:stop] = (rr + rb) / (2 * total - 1)

    return p[pairs]


def solve():
    return f"{probability(24690, 12345):.10f}"


if __name__ == "__main__":
    print(solve())
