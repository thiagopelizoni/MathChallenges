# Problem 835: https://projecteuler.net/problem=835

from math import log10, sqrt

from gmpy2 import lucasu_mod


def solve():
    exponent = 10**10
    mod = 1_234_567_891

    t = pow(10, exponent // 2, 12 * mod)
    hypotenuse_sum = t * (t + 2) * (2 * t - 1) // 12 - 2

    root2 = sqrt(2)
    k = int((exponent + log10(2 * root2)) / (2 * log10(1 + root2)))
    pell = lucasu_mod(2, -1, 2 * k + 1, 2 * mod)
    leg_sum = (pell - 1) // 2 - 2

    return (hypotenuse_sum + leg_sum - (3 + 4 + 5)) % mod


if __name__ == "__main__":
    print(solve())
