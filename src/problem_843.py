# Problem 843: https://projecteuler.net/problem=843
from itertools import product
from math import lcm

from sympy import ZZ, primefactors
from sympy.polys.galoistools import gf_factor, gf_pow_mod, gf_rem


def periods(n):
    circle = [1] + [0] * (n - 1) + [1]
    step = [1] + [0] * (n - 3) + [1, 0]
    _, factors = gf_factor(circle, 2, ZZ)

    orders = {1}
    for f, multiplicity in factors:
        a = gf_rem(step, f, 2, ZZ)
        if not a:
            continue

        order = 2 ** (len(f) - 1) - 1
        for p in primefactors(order):
            while order % p == 0 and gf_pow_mod(a, order // p, f, 2, ZZ) == [1]:
                order //= p

        local = [1]
        power = 1
        while power <= multiplicity:
            local.append(order * power)
            power *= 2
        orders = {lcm(i, j) for i, j in product(orders, local)}
    return orders


def solve():
    limit = 100
    all_periods = set()
    for n in range(3, limit + 1):
        all_periods.update(periods(n))
    return sum(all_periods)


if __name__ == "__main__":
    print(solve())
