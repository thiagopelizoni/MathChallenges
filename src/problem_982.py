# Problem 982: https://projecteuler.net/problem=982

from itertools import combinations_with_replacement, product

from scipy.optimize import linprog


def solve():
    faces = range(1, 7)
    pairs = list(combinations_with_replacement(faces, 2))
    rolls = list(product(faces, repeat=3))
    cost = [0] * len(pairs) + [-1] * len(rolls)
    bounds = [(0, 1)] * len(pairs) + [(0, None)] * len(rolls)

    rows = []
    rhs = []
    for i, roll in enumerate(rolls, start=len(pairs)):
        for j, hidden in enumerate(roll):
            visible = sorted(roll[:j] + roll[j + 1:])
            row = [0] * len(cost)
            row[i] = 1
            row[pairs.index(tuple(visible))] = hidden - visible[-1]
            rows.append(row)
            rhs.append(hidden)

    result = linprog(cost, A_ub=rows, b_ub=rhs, bounds=bounds)
    return f"{-result.fun / len(rolls):.6f}"


if __name__ == "__main__":
    print(solve())
