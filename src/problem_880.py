# Problem 880: https://projecteuler.net/problem=880

from math import gcd, isqrt


def h(n):
    limit = isqrt(isqrt(n))
    cubes = set()
    k = 1
    while k**3 <= 2 * limit:
        cubes.add(k**3)
        k += 1

    total = 0
    for v in range(-limit, limit + 1):
        if v == 0:
            continue
        v_twice_cube = abs(v) % 2 == 0 and abs(v) // 2 in cubes
        for u in range(1, 2 * limit + 1, 2):
            x = u * (u - 4 * v)**3
            y = 4 * v * (v + 2 * u)**3
            if x > n or (v > 0 and y > n):
                break
            if abs(x) > n or abs(y) > n or gcd(u, v) != 1:
                continue
            if v_twice_cube and u in cubes:
                continue

            m = isqrt(n // max(abs(x), abs(y)))
            total += (abs(x) + abs(y)) * m * (m + 1) * (2 * m + 1) // 6
    return total


def solve():
    return h(10**15) % (1031**3 + 2)


if __name__ == "__main__":
    print(solve())
