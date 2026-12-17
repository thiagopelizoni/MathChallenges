# Problem 911: https://projecteuler.net/problem=911

from math import exp, fsum, log, prod

from sympy import Rational, continued_fraction


def digits(x):
    a = continued_fraction(x)[1:]
    if len(a) % 2:
        a[-1:] = [a[-1] - 1, 1]
    return a


def solve():
    means = []
    for n in range(51):
        d = 1
        while d <= n:
            d *= 2

        x = Rational(1, 2 ** (d - n))
        a = digits(x)
        while len(a) < 4 or a[-2:] != a[:2][::-1]:
            d *= 2
            x += Rational(1, 2 ** (d - n))
            a = digits(x)

        b = digits(x + Rational(1, 2 ** (2 * d - n)))
        means.append(log(prod(b) / prod(a)) / (len(b) - len(a)))

    return f"{exp(fsum(means) / len(means)):.6f}"


if __name__ == "__main__":
    print(solve())
