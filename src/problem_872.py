# Problem 872: https://projecteuler.net/problem=872


def f(n, k):
    p = 1
    while p <= n - k:
        p *= 2

    total = k
    while p > 1:
        p //= 2
        if k + p <= n:
            k += p
            total += k

    return total


def solve():
    return f(10**17, 9**17)


if __name__ == "__main__":
    print(solve())
