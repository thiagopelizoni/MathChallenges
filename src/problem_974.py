# Problem 974: https://projecteuler.net/problem=974

from functools import cache


digits = range(1, 10, 2)


def extensions(r, need):
    for d in digits:
        yield d, (10 * r + d) % 105, need.symmetric_difference({d})


@cache
def count(n, r, need):
    if n == 0:
        return int(r == 0 and not need)
    return sum(count(n - 1, s, rest) for _, s, rest in extensions(r, need))


def solve(k=10**16):
    n = len(digits)
    r = 0
    need = frozenset(digits)
    while k > (size := count(n, r, need)):
        k -= size
        n += 2

    ans = 0
    for left in reversed(range(n)):
        for d, s, rest in extensions(r, need):
            size = count(left, s, rest)
            if k <= size:
                ans = 10 * ans + d
                r, need = s, rest
                break
            k -= size
    return ans


if __name__ == "__main__":
    print(solve())
