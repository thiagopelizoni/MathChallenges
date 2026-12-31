# Problem 972: https://projecteuler.net/problem=972

from collections import Counter
from math import gcd, lcm


def solve():
    n = 12
    scale = lcm(*range(1, n + 1))
    coords = set()
    for q in range(1, n + 1):
        step = scale // q
        coords.update(p * step for p in range(1 - q, q))

    points = []
    for x in coords:
        for y in coords:
            r2 = x * x + y * y
            if r2 < scale * scale:
                points.append((x, y, scale * scale + r2))

    total = 0
    for x, y, d in points:
        if not 0 <= y <= x:
            continue

        lines = Counter()
        for u, v, w in points:
            dx = u * d - x * w
            dy = v * d - y * w
            g = gcd(dx, dy)
            if g == 0:
                continue
            if dx < 0 or (dx == 0 and dy < 0):
                g = -g
            lines[dx // g, dy // g] += 1

        if x == 0:
            copies = 1
        elif y == 0 or x == y:
            copies = 4
        else:
            copies = 8
        total += copies * sum(m * (m - 1) for m in lines.values())

    return total


if __name__ == "__main__":
    print(solve())
