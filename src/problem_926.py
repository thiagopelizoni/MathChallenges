# Problem 926: https://projecteuler.net/problem=926

from sympy import factorial, factorint


def solve():
    n = 10_000_000
    mod = 10**9 + 7
    factors = factorint(factorial(n, evaluate=False))
    exponents = sorted(factors.values(), reverse=True)

    total = 0
    k = 1
    while k <= exponents[0]:
        last = exponents[0]
        bases = 1
        for e in exponents:
            if e < k:
                break
            q = e // k
            bases = bases * (q + 1) % mod
            last = min(last, e // q)

        total += (last - k + 1) * (bases - 1)
        k = last + 1

    return total % mod


if __name__ == "__main__":
    print(solve())
