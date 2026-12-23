# Problem 939: https://projecteuler.net/problem=939

from itertools import accumulate
from math import sumprod

from sympy import partition


def solve():
    n = 5000
    mod = 1234567891

    p = [int(partition(i)) for i in range(n + 1)]
    total = sumprod(reversed(p), accumulate(p))

    rows = [[1]]
    ties = close = 0
    for m in range(n // 2 + 1):
        if m:
            counts = (rows[m - k][min(k, m - k)] for k in range(1, m + 1))
            rows.append(list(accumulate(counts, initial=0)))

        limit = n - 2 * m
        row = rows[m][:limit + 1]
        row.extend([row[-1]] * (limit + 1 - len(row)))
        ties += sumprod(reversed(row), accumulate(row))

        if m:
            for parity in (0, 1):
                a = row[parity::2]
                b = prev[parity:limit + 1:2]
                close += sumprod(reversed(a), accumulate(b))
        prev = row

    return ((total - ties) // 2 - close) % mod


if __name__ == "__main__":
    print(solve())
