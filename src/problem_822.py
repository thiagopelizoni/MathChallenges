# Problem 822: https://projecteuler.net/problem=822

from heapq import heapreplace


def solve(n=10**4, rounds=10**16):
    mod = 1234567891
    values = list(range(2, n + 1))
    while rounds and values[0] < n:
        heapreplace(values, values[0] ** 2)
        rounds -= 1

    cycles, extra = divmod(rounds, len(values))
    exponent = pow(2, cycles, mod - 1)
    total = 0
    for i, value in enumerate(sorted(values)):
        term = pow(value, exponent, mod)
        if i < extra:
            term *= term
        total += term
    return total % mod


if __name__ == "__main__":
    print(solve())
