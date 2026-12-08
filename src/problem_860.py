# Problem 860: https://projecteuler.net/problem=860

from itertools import accumulate


def solve(n=9898):
    mod = 989898989
    fac = list(accumulate(range(1, n + 1), lambda f, k: f * k % mod, initial=1))
    inv = [1] * (n + 1)
    inv[n] = pow(fac[n], -1, mod)
    for k in range(n, 0, -1):
        inv[k - 1] = inv[k] * k % mod

    total = 0
    for mixed in range(0, n + 1, 2):
        pure = n - mixed
        limit = min(pure, mixed // 4)
        for diff in range(pure % 2, limit + 1, 2):
            gg = (pure + diff) // 2
            sg = (mixed + 4 * diff) // 2
            ways = inv[gg] * inv[pure - gg] * inv[sg] * inv[mixed - sg]
            total += 2 * ways if diff else ways

    return fac[n] * total % mod


if __name__ == "__main__":
    print(solve())
