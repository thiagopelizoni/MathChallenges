# Problem 864: https://projecteuler.net/problem=864

from math import isqrt

import numpy as np
from sympy import Sieve, integer_nthroot, mobius


def large_divisors(n, lim):
    kmax = (n * n + 1) // (lim + 1)**2
    for a0 in range(1, isqrt(kmax) + 1):
        k = np.arange(a0 * a0 + 1, min((a0 + 1)**2, kmax + 1), dtype=np.int64)
        rem = k % 4
        k = k[np.logical_or(rem == 1, rem == 2)]

        m = np.full_like(k, a0)
        den = k - a0 * a0
        p0, p1 = np.ones_like(k), np.full_like(k, a0)
        q0, q1 = np.zeros_like(k), np.ones_like(k)
        negative = True
        while k.size:
            if negative:
                yield from q1[np.logical_and(den == 1, q1 > lim)].tolist()

            a = (a0 + m) // den
            p = a * p1 + p0
            q = a * q1 + q0
            active = p <= n
            k = k[active]
            m = (a * den - m)[active]
            den = (k - m * m) // den[active]
            p0, p1 = p1[active], p[active]
            q0, q1 = q1[active], q[active]
            negative = not negative


def solve(n=123_567_101_113):
    lim = integer_nthroot(n * n, 3)[0]
    mu = np.fromiter(Sieve().mobiusrange(1, lim + 1), np.int8, count=lim)

    ans = n
    for a in range(2, isqrt(lim) + 1):
        aa = a * a
        hi = min(a - 1, isqrt(lim - aa))
        bs = np.arange(1 + a % 2, hi + 1, 2, dtype=np.int64)
        signs = mu[aa + bs * bs - 1]
        squarefree = signs != 0
        for b, sign in zip(bs[squarefree].tolist(), signs[squarefree].tolist()):
            bb = b * b
            mod = (aa + bb)**2
            r = (aa - bb) * pow(2 * a * b, -1, mod) % mod
            ans += sign * ((n - r) // mod + (n + r) // mod + 1)

    return ans + sum(int(mobius(d)) for d in large_divisors(n, lim))


if __name__ == "__main__":
    print(solve())
