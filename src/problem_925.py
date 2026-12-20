# Problem 925: https://projecteuler.net/problem=925

from bisect import bisect_right
from collections import Counter


def change(s):
    i = len(s) - 2
    while i >= 0 and s[i] >= s[i + 1]:
        i -= 1
    if i < 0:
        return -int(s)

    tail = s[i + 1:][::-1]
    j = bisect_right(tail, s[i])
    new = tail[j] + tail[:j] + s[i] + tail[j + 1:]
    return int(new) - int(s[i:])


def solve():
    digits = 16
    n = 10**digits
    total = (n - 1) * n * (2 * n - 1) // 6
    roots = range(1, 10)

    for k in range(1, digits + 1):
        zeros = '00' * (digits - k)
        total += sum(change(str(r * r) + zeros) for r in roots)
        if k == digits:
            break

        p = 10**k
        counts = Counter()
        short = set()
        next_roots = []
        for r in roots:
            square = r * r
            if square < p:
                short.add(square)
            tail = square % p
            lead = tail // (p // 10)
            for a in range(r, 10 * p, p):
                d = a * a // p % 10
                if d >= lead:
                    next_roots.append(a)
                else:
                    counts[d * p + tail] += 1

        for end, count in counts.items():
            s = str(end).zfill(k + 1)
            for j in range(digits - k):
                copies = count * 10**(digits - k - 1 - j)
                if end in short:
                    copies -= 1
                    total -= end * 10**(2 * j)
                total += copies * change(s + '00' * j)

        roots = next_roots

    return total % (10**9 + 7)


if __name__ == "__main__":
    print(solve())
