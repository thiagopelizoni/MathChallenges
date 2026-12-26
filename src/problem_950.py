# Problem 950: https://projecteuler.net/problem=950

from math import isqrt


def total(limit, coins, radicand):
    n = 2 * (coins + 1)
    m = min(limit, n - 1)
    ans = m * coins - (m // 2) * ((m - 1) // 2)
    share = 0

    while n <= limit:
        votes = coins
        while True:
            gap = n - 2 * votes
            price = 1 + isqrt(gap * gap // radicand)
            if votes * price <= coins:
                break
            votes = coins // price

        length = min(gap, limit - n + 1)
        ans += length * share + length * (length - 1) // 2
        share = coins - votes * price
        n += gap

    return ans


def solve():
    ans = 0
    for k in range(1, 7):
        coins = 10**k + 1
        ans += total(10**16, coins, coins)
    return ans % 10**9


if __name__ == "__main__":
    print(solve())
