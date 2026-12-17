# Problem 907: https://projecteuler.net/problem=907

from collections import Counter

from sympy import GF, SparseMatrix


age = str.maketrans("BRbr", "br..")


def attach(paths, end, fits):
    yield end, paths
    for i, path in enumerate(paths):
        for j, old in enumerate(path):
            if old in fits:
                other = path[1 - j].translate(age)
                yield other, paths[:i] + paths[i + 1:]


def add_cup(paths):
    for base, rest in attach(paths, "B", "b"):
        for rim, left in attach(rest, "R", "Br"):
            new = tuple(p.translate(age) for p in left) + (base + rim,)
            if len(new) == 1 or ".." not in new:
                yield new


def solve():
    n = 10**7
    mod = 1_000_000_007
    states = [()]
    moves = Counter()
    for i, paths in enumerate(states):
        for new in add_cup(paths):
            if new not in states:
                states.append(new)
            moves[i, states.index(new)] += 1

    size = len(states)
    matrix = SparseMatrix(size, size, moves).to_DM(domain=GF(mod))
    counts = (matrix**n).to_list()[0]
    return 2 * sum(int(c) for c, s in zip(counts, states) if len(s) == 1) % mod


if __name__ == "__main__":
    print(solve())
