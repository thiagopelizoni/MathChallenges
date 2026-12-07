# Problem 852: https://projecteuler.net/problem=852

import numpy as np
from scipy.stats import hypergeom


def score_bounds(n, depth):
    fair, unfair = np.ogrid[1:n + 1, 1:n + 1]
    for tosses in range(depth, -1, -1):
        heads = np.arange(tosses + 1)
        likelihood = np.exp2(heads * np.log2(3) - tosses)
        biased = unfair * likelihood[:, None, None]
        guess = (20 + 50) * np.minimum(fair, biased)

        if tosses == depth:
            loss = np.stack((np.zeros_like(guess), guess))
        else:
            after_toss = (loss[:, :-1] + loss[:, 1:]) / 2
            loss = np.minimum(guess, fair + biased + after_toss)

    remaining = fair + unfair
    weight = hypergeom.pmf(fair, 2 * n, n, remaining) / remaining
    best, worst = (loss[:, 0] * weight).sum(axis=(1, 2))
    perfect = 2 * n * 20
    return perfect - worst, perfect - best


def solve():
    depth = 1
    while True:
        low, high = score_bounds(50, depth)
        if f"{low:.6f}" == f"{high:.6f}":
            return f"{low:.6f}"
        depth *= 2


if __name__ == "__main__":
    print(solve())
