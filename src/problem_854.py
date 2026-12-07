# Problem 854: https://projecteuler.net/problem=854


def solve(limit=1_000_000):
    mod = 1_234_567_891
    product = 2 if limit >= 3 else 1
    previous, current = 0, 1

    for k in range(1, limit // 2 + 1):
        factor = current
        if k % 2:
            factor += 2 * previous
        product = product * factor % mod
        previous, current = current, (previous + current) % mod

    return product


if __name__ == "__main__":
    print(solve())
