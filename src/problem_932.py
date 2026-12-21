# Problem 932: https://projecteuler.net/problem=932

from sympy.ntheory.factor_ import udivisors


def solve(n=16):
    limit = 10**n
    squares = set()
    for k in range(1, n):
        base = 10**k
        m = base - 1
        for d in udivisors(m)[1:]:
            q = m // d
            r = m if q == 1 else d * pow(d, -1, q)
            square = r * r
            a, b = divmod(square, base)
            if square < limit and b >= base // 10 and a + b == r:
                squares.add(square)
    return sum(squares)


if __name__ == "__main__":
    print(solve())
