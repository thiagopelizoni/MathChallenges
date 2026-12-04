# Problem 838: https://projecteuler.net/problem=838
from bisect import bisect_right
from decimal import Decimal
from math import prod

from sympy import sieve


def solve(n=10**6):
    forced = []
    sevens = []
    nines = []
    for p in sieve.primerange(2, n + 1):
        digit = p % 10
        if digit == 3 or (digit == 7 and p**3 <= n):
            forced.append(p)
        elif digit == 7:
            sevens.append(p)
        elif digit == 9:
            nines.append(p)

    best = 1
    if nines:
        sevens = sevens[:bisect_right(sevens, n // nines[0])]
        left = best = prod(sevens)
        right = 1
        j = 0
        for p in reversed(sevens):
            left //= p
            while j < len(nines) and p * nines[j] <= n:
                right *= nines[j]
                j += 1
            best = min(best, left * right)

    return f"{Decimal(prod(forced) * best).ln():.6f}"


if __name__ == "__main__":
    print(solve())
