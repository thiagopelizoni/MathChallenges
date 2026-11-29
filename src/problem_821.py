# Problem 821: https://projecteuler.net/problem=821

from collections import defaultdict

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array


def coverage(values):
    limit = values[-1]
    outputs = defaultdict(list)
    triangles = defaultdict(list)
    weights = []
    for j, x in enumerate(values):
        triple = (x, 2 * x, 3 * x)
        weights.append(sum(y <= limit for y in triple))
        for y in triple:
            outputs[y].append(j)
        for y in (6 * x, 3 * x, 2 * x):
            triangles[y].append(j)

    rows, cols = [], []
    for i, group in enumerate([*outputs.values(), *triangles.values()]):
        rows.extend([i] * len(group))
        cols.extend(group)
    matrix = coo_array((np.ones(len(rows)), (rows, cols))).tocsc()
    result = milp(-np.array(weights), integrality=1, bounds=Bounds(0, 1),
                  constraints=LinearConstraint(matrix, -np.inf, 1),
                  options={"mip_rel_gap": 0})
    if not result.success:
        raise RuntimeError(result.message)
    return round(-result.fun)


def solve(n=10**16):
    values = []
    power = 1
    while power <= n:
        x = power
        while x <= n:
            values.append(x)
            x *= 3
        power *= 2
    values.sort()

    total = previous = 0
    while values:
        bound = n // values[-1]
        count = bound - bound // 2 - bound // 3 + bound // 6
        if count > previous:
            total += (count - previous) * coverage(values)
            previous = count
        values.pop()
    return total


if __name__ == "__main__":
    print(solve())
