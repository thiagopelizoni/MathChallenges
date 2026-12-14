# Problem 887: https://projecteuler.net/problem=887

from itertools import count


def solve():
    n = 7**10
    total = n * (n - 1) // 2

    for d in range(1, 8):
        for q in count():
            k = max(0, q - d)
            capacity = 2**q - 2**k + 1 + k
            if capacity >= n:
                break
            total += n - capacity

    return total


if __name__ == "__main__":
    print(solve())
