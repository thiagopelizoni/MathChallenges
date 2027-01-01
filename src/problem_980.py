# Problem 980: https://projecteuler.net/problem=980

from collections import Counter


def solve():
    one, x, y, z = range(1, 5)
    mul = {
        one: (x, y, z),
        x: (-one, -z, y),
        y: (z, -one, -x),
        z: (-y, x, -one),
    }
    for q in (one, x, y, z):
        mul[-q] = tuple(-v for v in mul[q])

    a = 88_888_888
    counts = Counter()
    for _ in range(10**6):
        q = one
        for _ in range(50):
            q = mul[q][a % 3]
            a = 8888 * a % 888_888_883
        counts[q] += 1

    total = counts[one] ** 2 + counts[-one] ** 2
    for q in (x, y, z):
        total += 2 * counts[q] * counts[-q]
    return total


if __name__ == "__main__":
    print(solve())
