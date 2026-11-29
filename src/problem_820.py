# Problem 820: https://projecteuler.net/problem=820


def solve(n=10**7):
    total = 0
    for k in range(1, n + 1):
        remainder = pow(10, n - 1, k)
        total += 10 * remainder // k
    return total


if __name__ == "__main__":
    print(solve())
