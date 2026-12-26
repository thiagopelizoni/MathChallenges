# Problem 952: https://projecteuler.net/problem=952

from collections import Counter

from sympy import factorial, factorint, n_order


def solve():
    p = 10**9 + 7
    n = 10**7
    powers = Counter()

    for q, e in factorint(factorial(n, evaluate=False)).items():
        v = min(2, e) if q == 2 else 1
        d = n_order(p, q**v)
        while v < e and pow(p, d, q**(v + 1)) == 1:
            v += 1

        factors = factorint(d)
        if v < e:
            factors[q] = factors.get(q, 0) + e - v
        for r, k in factors.items():
            powers[r] = max(powers[r], k)

    ans = 1
    for q, e in powers.items():
        ans = ans * pow(q, e, p) % p
    return ans


if __name__ == "__main__":
    print(solve())
