# Problem 904: https://projecteuler.net/problem=904

from math import ceil, gcd, log2

from gmpy2 import asin, atan2, cbrt, context, radians, tan


def bounds(x, limit):
    u, v = x.as_integer_ratio()
    a, b = 0, 1
    c, d = 1, 1
    while True:
        p, q = a + c, b + d
        if p * p + q * q > limit:
            return (a, b), (c, d)
        if p * v < q * u:
            a, b = p, q
        else:
            c, d = p, q


def perimeter(alpha, limit):
    x = tan(asin(4 * tan(alpha) / 3) / 4)
    choices = []
    for t in (x, (1 - x) / (1 + x)):
        for p, q in bounds(t, limit):
            if p == 0 or p == q:
                continue
            a, b, c = 2 * p * q, q * q - p * p, q * q + p * p
            d = gcd(a, b, c)
            a, b, c = a // d, b // d, c // d
            k = limit // c
            theta = atan2(3 * a * b, 2 * c * c)
            choices.append((abs(theta - alpha), -a * b * k * k, (a + b + c) * k))
    return min(choices)[2]


def solve():
    n = 45_000
    limit = 10**10
    with context(precision=4 * ceil(log2(2 * limit))):
        return sum(perimeter(radians(cbrt(k)), limit) for k in range(1, n + 1))


if __name__ == "__main__":
    print(solve())
