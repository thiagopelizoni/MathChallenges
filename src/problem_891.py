# Problem 891: https://projecteuler.net/problem=891

from itertools import permutations

from sympy import divisors, totient


def solve():
    hour, minute, second = 1, 12, 12 * 60
    u, v = minute - hour, second - hour
    denominators = set()

    for h, m, s in permutations((hour, minute, second)):
        x, y = m - h, s - h
        det = abs(v * x - u * y)
        if det == 0:
            continue

        for d in divisors(det):
            if (x - u) % d or (y - v) % d:
                denominators.add(d)

    return sum(totient(d) for d in denominators)


if __name__ == "__main__":
    print(solve())
