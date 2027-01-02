# Problem 983: https://projecteuler.net/problem=983

from functools import cache
from itertools import combinations, count
from math import isqrt


def find_cube(vectors, dim):
    steps = vectors + [-v for v in vectors]
    forbidden = {u + v for u in steps for v in steps}

    @cache
    def conflicts(group, parity):
        total = sum(group)
        for k in range(parity, len(group) + 1, 2):
            for negative in combinations(group, k):
                if total - 2 * sum(negative) in forbidden:
                    return True
        return False

    def compatible(chosen, v):
        for size in range(4, dim, 2):
            for t in combinations(chosen, size - 1):
                group = t + (v,)
                if conflicts(group, 0) or conflicts(group, 1):
                    return False
        return True

    def extend(chosen, remaining):
        need = dim - len(chosen)
        if need == 0:
            if dim < 4 or dim % 2 or not conflicts(chosen, 0):
                return chosen
            if not conflicts(chosen, 1):
                return (-chosen[0],) + chosen[1:]
            return None

        for i in range(len(remaining) - need + 1):
            v = remaining[i]
            if compatible(chosen, v):
                result = extend(chosen + (v,), remaining[i + 1:])
                if result:
                    return result

    return extend((), vectors)


def solve():
    dim = 1
    while 2 ** (dim - 1) < 500:
        dim += 1

    for n in count(1):
        vectors = []
        for x in range(1, isqrt(n) + 1):
            y = isqrt(n - x * x)
            if x * x + y * y == n:
                vectors.extend((complex(x, y), complex(-y, x)))
        if len(vectors) >= dim and find_cube(vectors, dim):
            return n


if __name__ == "__main__":
    print(solve())
