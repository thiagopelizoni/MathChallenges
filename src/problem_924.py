# Problem 924: https://projecteuler.net/problem=924

from bisect import bisect_right
from math import gcd

from sympy.ntheory.generate import cycle_length


def f(x):
    return x * x + 2


def bigger(s):
    for i in range(len(s) - 2, -1, -1):
        if s[i] < s[i + 1]:
            tail = sorted(s[i + 1:])
            j = bisect_right(tail, s[i])
            digit = tail[j]
            tail[j] = s[i]
            return int(s[:i] + digit + "".join(tail))
    return 0


def weights(n, period, start=0):
    for i in range(1, min(n, start + period) + 1):
        yield 1 if i <= start else 1 + (n - i) // period


def solve(n=10**16):
    mod = 10**9 + 7
    k = 1
    tails = [str(d) for d in range(0, 10, 2) if f(f(d)) % 10 == d]
    while tails:
        k += 1
        longer = []
        for tail in tails:
            for d in range(int(tail[0]), 10):
                s = str(d) + tail
                x = int(s)
                if (f(x) - x) % 2**k == 0:
                    longer.append(s)
        tails = longer

    m = 10**k
    a = total = 0
    while a < m or (f(a) - a) % 2**k:
        if not n:
            return total % mod
        a = f(a)
        total += bigger(str(a))
        n -= 1

    def step(x):
        return f(x) % mod

    x = step(a)
    period, start = next(cycle_length(step, x))
    for count in weights(n, period, start):
        total += count * x
        x = step(x)

    x = y = a % m
    slope = 1
    period = 0
    while True:
        slope = 2 * y * slope % m
        y = f(y) % m
        period += 1
        d = y - x
        if d * d % m == 0 and d * (slope - 1) % m == 0:
            break

    short = (k + 1) // 2
    for count in weights(n, period):
        x = f(x) % m
        y = f(y) % m
        s = str(x).zfill(k)[-short:]
        b = bigger(s)
        if b:
            total += count * (b - int(s))
            continue

        d = y - x
        z = x
        for copies in weights(count, m // gcd(m, d)):
            total += copies * (bigger(str(z).zfill(k)) - z)
            z = (z + d) % m

    return total % mod


if __name__ == "__main__":
    print(solve())
