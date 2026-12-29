# Problem 969: https://projecteuler.net/problem=969

from math import factorial

from sympy import harmonic, primorial


def solve():
    limit = 10**18
    total = limit

    for j in range(1, limit):
        step = primorial(j, nth=False)
        m = (limit - j) // step
        if m == 0:
            break

        coeff = (-step) ** j // factorial(j)
        total += coeff * int(harmonic(m, -j))

    return total % (10**9 + 7)


if __name__ == "__main__":
    print(solve())
