# Problem 873: https://projecteuler.net/problem=873

from gmpy2 import comb


def words(p, q, r, mod):
    n = p + q
    gaps = int(comb(n + r, n) % mod)
    if p == 0 or q == 0:
        return gaps

    splits = 1
    total = 0
    limit = min(n - 1, 2 * min(p, q), r // 2)
    for t in range(1, limit + 1):
        den = (n + r) * (n + r - 1)
        gaps = gaps * r * (r - 1) * pow(den, -1, mod) % mod
        r -= 2

        if t % 2:
            total += 2 * splits * gaps
        else:
            k = t // 2
            inv = pow(k, -1, mod)
            total += splits * (n - t) * inv * gaps
            splits = splits * (p - k) * (q - k) * inv * inv % mod

    return total % mod


def solve():
    return words(10**6, 10**7, 10**8, 1_000_000_007)


if __name__ == "__main__":
    print(solve())
