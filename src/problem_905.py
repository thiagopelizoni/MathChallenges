# Problem 905: https://projecteuler.net/problem=905


def turns(a, b, c):
    (x, i), (y, j), (_, k) = sorted(((a, 1), (b, 2), (c, 3)))
    total = 0
    while x != y:
        q = (y - 1) // x
        y -= q * x
        pairs, odd = divmod(q, 2)
        total += 3 * pairs
        if odd:
            total += (k - j) % 3
            j, k = k, j
        x, y = y, x
        i, j = j, i
    return total + k


def solve():
    total = 0
    for a in range(1, 8):
        for b in range(1, 20):
            x, y = a**b, b**a
            total += turns(x, y, x + y)
    return total


if __name__ == "__main__":
    print(solve())
