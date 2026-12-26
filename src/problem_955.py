# Problem 955: https://projecteuler.net/problem=955

from sympy import divisors


def solve():
    n = 0
    m = 2
    for _ in range(1, 70):
        p = m * (m + 1)
        d = max(x for x in divisors(p) if x < m and (p // x - x) % 2)
        k = (p // d - d - 1) // 2
        n += k
        m = d + k
    return n


if __name__ == "__main__":
    print(solve())
