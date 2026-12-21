# Problem 927: https://projecteuler.net/problem=927

from sympy import primefactors, sieve
from sympy.ntheory.generate import cycle_length


def returns_to_zero(p, q):
    def step(x):
        return (pow(x, p, q) + 1) % q

    return 0 in cycle_length(step, 1, values=True)


def solve():
    limit = 10**7
    products = [1]
    for q in sieve.primerange(limit + 1):
        if q % 4 == 3:
            continue
        if all(returns_to_zero(p, q) for p in reversed(primefactors(q - 1))):
            products += [m * q for m in products if m * q <= limit]

    return sum(products)


if __name__ == "__main__":
    print(solve())
