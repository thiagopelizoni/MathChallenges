# Problem 889: https://projecteuler.net/problem=889

from math import comb


def f(k, t, r):
    mod = 1_000_062_031
    d = pow(2, k, mod) + 1
    a = pow(pow(2, t, mod) + 1, r, mod)
    term = d - a
    total = term
    pos = 1

    for i in range(1, r + 1):
        c = comb(r, i)
        e = i * t
        while c:
            c, digit = divmod(c, 2)
            if digit:
                total += (e - pos) * term
                step = d * pow(2, e, mod) % mod
                total += step - term
                term = (term + step) % mod
                pos = e + 1
            e += 1

    return (total + (k - pos) * term) % mod


def solve():
    return f(10**18 + 31, 10**14 + 31, 62)


if __name__ == "__main__":
    print(solve())
