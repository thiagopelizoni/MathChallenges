# Problem 921: https://projecteuler.net/problem=921

from sympy import n_order, sqrt_mod


def solve():
    m = 1_618_034
    mod = 398_874_989
    r = sqrt_mod(5, mod)
    inv2 = pow(2, -1, mod)
    inv2r = pow(2 * r, -1, mod)
    period = n_order(5, mod - 1)

    prev, f = 1, 1
    total = 0
    for _ in range(2, m + 1):
        e = pow(5, f, mod - 1)
        x = pow(2 + r, e, mod)
        y = pow(2 - r, e, mod)
        p = (x - y) * inv2r % mod
        q = (x + y) * inv2 % mod
        total += pow(p, 5, mod) + pow(q, 5, mod)
        prev, f = f, (prev + f) % period

    return total % mod


if __name__ == "__main__":
    print(solve())
