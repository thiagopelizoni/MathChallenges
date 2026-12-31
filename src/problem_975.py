# Problem 975: https://projecteuler.net/problem=975

from itertools import combinations
from math import cos, fsum, pi

from sympy import primerange


def turns(a, b):
    s, t = (a + b) // 2, (b - a) // 2
    points = []
    for k in range(s + 1):
        if 2 * k != s:
            phase = a * k % (2 * s)
            points.append((2 * t * k, -cos(pi * phase / s)))
    for k in range(1, 2 * t, 2):
        if k != t:
            phase = a * k % (4 * t)
            points.append((s * k, -t / s * cos(pi * phase / (2 * t))))
    return [h for _, h in sorted(points)]


def variation(a, b, c, d):
    x, y = turns(a, b), turns(c, d)
    mid_x, mid_y = len(x) // 2 - 1, len(y) // 2 - 1
    i = j = 0
    h = -1
    changes = []
    while i != mid_x or j != mid_y:
        u = x[i + 1] if j % 2 == 0 else x[i]
        v = y[j + 1] if i % 2 == 0 else y[j]
        rising = i % 2 == j % 2
        if (u < v) == rising:
            i += 1 if j % 2 == 0 else -1
            z = u
        else:
            j += 1 if i % 2 == 0 else -1
            z = v
        changes.append(abs(z - h))
        h = z
    return fsum(changes) + abs(h)


def solve():
    pairs = combinations(primerange(500, 1001), 2)
    total = fsum(variation(p, q, p, 2 * q - p) for p, q in pairs)
    return f"{total:.5f}"


if __name__ == "__main__":
    print(solve())
