# Problem 956: https://projecteuler.net/problem=956

from math import comb

from sympy import primerange, primitive_root


def solve(n=1000):
    mod = 999_999_001
    root = pow(primitive_root(mod), (mod - 1) // n, mod)
    exponents = {}
    for p in primerange(2, n + 1):
        e = 0
        q = p
        while q <= n:
            for k in range(q, n + 1, q):
                e += comb(n - k + 2, 2)
            q *= p
        exponents[p] = e

    total = 0
    x = 1
    for _ in range(n):
        product = 1
        for p, e in exponents.items():
            r = p * x % mod
            if r == 1:
                factor = e + 1
            else:
                factor = (pow(r, e + 1, mod) - 1) * pow(r - 1, -1, mod)
            product = product * factor % mod
        total += product
        x = x * root % mod

    return total * pow(n, -1, mod) % mod


if __name__ == "__main__":
    print(solve())
