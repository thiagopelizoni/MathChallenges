# Problem 885: https://projecteuler.net/problem=885

from math import comb


def sorted_digit_sum(n):
    total = 0
    for k in range(1, n + 1):
        ones = (10**k - 1) // 9
        for d in range(1, 10):
            count = comb(n, k) * (10 - d)**k * d**(n - k)
            total += count * ones
    return total


def solve():
    return sorted_digit_sum(18) % 1123455689


if __name__ == "__main__":
    print(solve())
