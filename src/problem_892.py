# Problem 892: https://projecteuler.net/problem=892


def solve():
    n = 10**7
    mod = 1_234_567_891

    total = 0
    num = den = 1
    for k in range(1, n // 2 + 1):
        odd = k * (k - 1) * num
        even = (2 * k - 1) ** 2 * num
        total = (k * k * total + 2 * (odd + even)) % mod
        num = 4 * even % mod
        den = k * k * den % mod

    return total * pow(den, -1, mod) % mod


if __name__ == "__main__":
    print(solve())
