# Problem 877: https://projecteuler.net/problem=877


def solve(n=10**18):
    a, b = 0, 3
    ans = 0
    while b <= n:
        ans ^= b
        a, b = b, a ^ (b << 1)
    return ans


if __name__ == "__main__":
    print(solve())
