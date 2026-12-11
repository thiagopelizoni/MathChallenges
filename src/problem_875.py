# Problem 875: https://projecteuler.net/problem=875

from sympy import Poly, sieve, summation, symbols


def qsum(n):
    i, x = symbols("i x")
    powers = Poly(summation(i**7, (i, 1, x)), x)
    totients = sieve.totientrange(1, n + 1)

    ans = 0
    lo = 1
    while lo <= n:
        k = n // lo
        hi = n // k
        block = 0
        for m in range(lo, hi + 1):
            phi = next(totients)
            if m % 2:
                block += m**3 * phi
            elif m % 4 == 0:
                block += 16 * m**3 * phi
        ans += block * int(powers.eval(k))
        lo = hi + 1
    return ans


def solve():
    return qsum(12_345_678) % 1_001_961_001


if __name__ == "__main__":
    print(solve())
