# Problem 958: https://projecteuler.net/problem=958

from itertools import count
from math import isqrt

from gmpy2 import fib


def solve():
    n = 10**12 + 39
    root = isqrt(n - 1) + 1

    def pairs(a, b, left):
        if fibs[left + 2] * a + fibs[left + 1] * b < root:
            return
        if left == 0:
            yield a, b
        else:
            yield from pairs(a + b, a, left - 1)
            yield from pairs(a + b, b, left - 1)

    for k in count(1):
        fibs = [int(fib(i)) for i in range(k + 2)]
        best = (2 * k + 2, n)

        for a, b in pairs(2, 1, k - 1):
            u = pow(b, -1, a)
            first = n * u % a or a
            for t in range(first, (n - a) // b + 1, a):
                x, y = (n - b * t) // a, t
                steps = k
                while y and steps <= best[0]:
                    q, r = divmod(x, y)
                    x, y = y, r
                    steps += q

                if steps > best[0] or x != 1:
                    continue
                m = (n * u - t) // a
                inv = pow(m, -1, n)
                m = min(m, n - m, inv, n - inv)
                best = min(best, (steps, m))

        if best[1] < n:
            return best[1]


if __name__ == "__main__":
    print(solve())
