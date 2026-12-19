# Problem 916: https://projecteuler.net/problem=916

from gmpy2 import comb


def solve():
    n = 10**8
    mod = 10**9 + 7

    balanced = comb(2 * n, n) // (n + 1)
    shifted = 3 * n * balanced // (n + 2)

    return (pow(balanced, 2, mod) + pow(shifted, 2, mod)) % mod


if __name__ == "__main__":
    print(solve())
