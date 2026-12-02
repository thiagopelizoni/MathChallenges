# Problem 830: https://projecteuler.net/problem=830

from math import comb

from sympy.discrete.convolutions import convolution
from sympy.ntheory.modular import crt


def binomial_classes(n, p, mod):
    row = [1] + [0] * (p - 1)
    base = [1, 1]
    while n:
        n, odd = divmod(n, 2)
        if odd:
            row = [c % mod for c in convolution(row, base, cycle=p)]
        if n:
            base = [c % mod for c in convolution(base, base, cycle=p)]
    return row


def sum_mod(n, p, mod):
    row2 = binomial_classes(n - 2, p, mod)
    row1 = convolution(row2, [1, 1], cycle=p)
    row0 = convolution(row1, [1, 1], cycle=p)

    choose_two = comb(n, 2)
    total = 0
    for r in range(p):
        s0 = row0[r]
        s1 = n * row1[r - 1]
        s2 = n * (n - 1) * row2[r - 2] + s1
        total += pow(r, n, mod) * s0
        total += n * pow(r, n - 1, mod) * (s1 - r * s0)
        total += choose_two * pow(r, n - 2, mod) * (s2 - 2 * r * s1 + r**2 * s0)
    return total % mod


def solve():
    n = 10**18
    primes = (83, 89, 97)
    moduli = [p**3 for p in primes]
    residues = [sum_mod(n, p, mod) for p, mod in zip(primes, moduli)]
    return int(crt(moduli, residues)[0])


if __name__ == "__main__":
    print(solve())
