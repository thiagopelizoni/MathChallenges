# Problem 909: https://projecteuler.net/problem=909


def solve():
    def t(n):
        return n * (n + 1)

    def h(n):
        return t(t(n * t(n)))

    return h(h(1)) % 10**9


if __name__ == "__main__":
    print(solve())
