# Problem 845: https://projecteuler.net/problem=845

from numpy import convolve, ones
from sympy import primerange


def d(n):
    one_digit = ones(10, dtype=object)
    ways = [[1]]
    while True:
        row = convolve(ways[-1], one_digit)
        ways.append(row)
        primes = list(primerange(len(row)))
        if sum(row[p] for p in primes) >= n:
            break

    value = s = 0
    for row in reversed(ways[:-1]):
        for digit in range(10):
            t = s + digit
            count = sum(row[p - t] for p in primes if 0 <= p - t < len(row))
            if n <= count:
                value = 10 * value + digit
                s = t
                break
            n -= count
    return value


def solve():
    return d(10**16)


if __name__ == "__main__":
    print(solve())
