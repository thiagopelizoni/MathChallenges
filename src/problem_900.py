# Problem 900: https://projecteuler.net/problem=900


def solve():
    mod = 900497239
    prev, block = 0, 2
    total = block

    for e in range(3, 10**4 + 1):
        q = pow(2, e - 3, mod)
        prev, block = block, 8 * (prev + q * (q + 1)) % mod
        total += block

    return total % mod


if __name__ == "__main__":
    print(solve())
