# Problem 899: https://projecteuler.net/problem=899


def solve():
    n = 7**17
    total = 0
    power = 2
    while power <= n + 1:
        total += power * ((n + 1) // power) - 1
        power *= 2
    return total


if __name__ == "__main__":
    print(solve())
