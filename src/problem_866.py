# Problem 866: https://projecteuler.net/problem=866


def solve(n=100):
    mod = 987654319
    expected = [1]
    for size in range(1, n + 1):
        total = sum(expected[left] * expected[size - 1 - left] for left in range(size))
        expected.append((2 * size - 1) * total % mod)
    return expected[n]


if __name__ == "__main__":
    print(solve())
