# Problem 973: https://projecteuler.net/problem=973


def solve():
    n = 10**4
    mod = 10**9 + 7
    powers = [pow(2, j, mod) for j in range(n)]

    total = 0
    bit = 1
    while bit <= n:
        odd = [0] * (n + 1)
        small_first = 0
        for i in range(bit, n + 1):
            j = i - bit
            small_first += odd[i - 1] - odd[j]
            odd[i] = (small_first + powers[j] - 2 * odd[j]) % mod

        total += bit * odd[n]
        bit *= 2

    return (total - n % 2) % mod


if __name__ == "__main__":
    print(solve())
