# Problem 848: https://projecteuler.net/problem=848

from fractions import Fraction


def winning_pairs(m, n):
    wins = sum(max(n - k, 0) for k in range(min(m, 3)))
    start = 3
    while start < min(m, n):
        width = min(start, m - start)
        wins += width * (n - start)
        start *= 2
    return wins


def solve():
    total = Fraction(0)
    for i in range(21):
        m = 7**i
        for j in range(21):
            n = 5**j
            total += Fraction(winning_pairs(m, n), m * n)
    return f"{total:.8f}"


if __name__ == "__main__":
    print(solve())
