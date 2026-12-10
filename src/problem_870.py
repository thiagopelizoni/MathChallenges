# Problem 870: https://projecteuler.net/problem=870

from fractions import Fraction


def solve(n=123456):
    a = [1]
    p = q = 1
    i = j = lag_start = 0
    bounds = []

    for _ in range(1, n):
        while True:
            x, y = a[i], a[j]
            if x * q > y * p:
                if not bounds or x * bounds[-1][1] < y * bounds[-1][0]:
                    bounds.append((x, y, i, j))
                j += 1
            else:
                lag_start = i

            lag = i - j
            if i - lag_start > lag:
                break
            a.append(x + a[j])
            i += 1

        p, q, i, j = bounds.pop()
        del a[i + 1:]

    return f"{Fraction(p, q):.10f}"


if __name__ == "__main__":
    print(solve())
