# Problem 977: https://projecteuler.net/problem=977


def solve():
    n = 10**6
    mod = 10**9 + 7

    total = 0
    for k in range(1, n + 1):
        q, r = divmod(n, k)
        cycles = pow(q, k - r, mod) * pow(q + 1, r, mod) % mod
        tails = (n - 1) // k
        total += (1 + tails * tails) * cycles

    total -= 2 * (n - 1)
    for q in range(2, n):
        count = (n - 1) // q
        powers = (pow(q, count, mod) - 1) * pow(q - 1, -1, mod) % mod
        total -= 2 * q * q * powers

    return total % mod


if __name__ == "__main__":
    print(solve())
