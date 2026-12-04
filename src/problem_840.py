# Problem 840: https://projecteuler.net/problem=840

from sympy import sieve
from sympy.discrete.convolutions import convolution_int


def solve():
    n = 50_000
    mod = 999_676_999

    d = [0] * (n + 1)
    d[1] = 1
    for p in sieve.primerange(n + 1):
        power = p
        while power <= n:
            for k in range(power, n + 1, power):
                d[k] += k // p
            power *= p

    b = [0] * (n + 1)
    for k in range(1, n + 1):
        term = k
        for j in range(k, n + 1, k):
            term = term * d[k] % mod
            b[j] = (b[j] + term) % mod

    g = [0] * (n + 1)
    g[0] = 1

    def fill(lo, hi):
        if hi - lo == 1:
            if lo:
                g[lo] = g[lo] * pow(lo, -1, mod) % mod
            return

        mid = (lo + hi) // 2
        fill(lo, mid)
        cross = convolution_int(g[lo:mid], b[: hi - lo])
        for i, value in enumerate(cross[mid - lo : hi - lo], mid):
            g[i] = (g[i] + value) % mod
        fill(mid, hi)

    fill(0, n + 1)
    return sum(g[1:]) % mod


if __name__ == "__main__":
    print(solve())
