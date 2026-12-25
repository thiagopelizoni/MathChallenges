# Problem 945: https://projecteuler.net/problem=945

from itertools import product

from sympy import ZZ
from sympy.polys.galoistools import gf_degree, gf_factor, gf_rem, gf_sqr, gf_value


def solve():
    n = 10**7
    bits = list(map(int, f"{n:b}"))
    total = n + 1

    for k in range(1, len(bits)):
        d = (k + 1) // 2
        for middle in product((0, 1), repeat=d - 1):
            p = [1, *middle, 1 - k % 2]
            b = gf_sqr(p, 2, ZZ)
            if k % 2:
                b.pop()

            multiples = n >> k
            rem = gf_rem(bits, b, 2, ZZ)
            if (n ^ gf_value(rem, 2)) > n:
                multiples -= 1

            phi = 2**d
            for f, _ in gf_factor(p, 2, ZZ)[1]:
                phi -= phi // 2**gf_degree(f)
            total += multiples * phi

    return total


if __name__ == "__main__":
    print(solve())
