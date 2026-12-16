# Problem 906: https://projecteuler.net/problem=906

from decimal import Decimal


def solve():
    n = 20_000
    weight = total = Decimal(1)

    for k in range(1, n):
        weight = 2 * (n + (n - k) * weight) / (2 * n - k)
        total += weight / (k + 1)

    return f"{total / n:.10f}"


if __name__ == "__main__":
    print(solve())
