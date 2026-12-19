# Problem 917: https://projecteuler.net/problem=917


def add_point(hull, i, x):
    while len(hull) >= 2:
        j, y = hull[-2]
        k, z = hull[-1]
        if (z - y) * (i - k) < (x - z) * (k - j):
            break
        hull.pop()
    hull.append((i, x))


def solve(n=10**7):
    s = 102022661
    mod = 998388889
    rows, cols = [], []
    total = 0

    for i in range(n):
        a = s
        b = a * a % mod
        s = b * b % mod
        total += a + b
        add_point(rows, i, a)
        add_point(cols, i, b)

    i, a = rows.pop()
    j, b = cols.pop()
    while rows and cols:
        p, x = rows[-1]
        q, y = cols[-1]
        if (a - x) * (j - q) >= (b - y) * (i - p):
            total += (i - p) * b
            i, a = rows.pop()
        else:
            total += (j - q) * a
            j, b = cols.pop()

    return total + i * b + j * a


if __name__ == "__main__":
    print(solve())
