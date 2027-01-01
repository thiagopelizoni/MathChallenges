# Problem 978: https://projecteuler.net/problem=978

from decimal import Decimal


def solve():
    n = 50
    prev_second, second = 1, 1
    prev_third, third = 1, 1

    for t in range(3, n + 1):
        prev_second, second = second, second + prev_second
        prev_third, third = third, third + 3 * prev_third

    variance = Decimal(second - 1)
    central = third - 3 * second + 2
    return f"{central / (variance * variance.sqrt()):.8f}"


if __name__ == "__main__":
    print(solve())
