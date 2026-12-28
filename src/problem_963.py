# Problem 963: https://projecteuler.net/problem=963

from collections import Counter
from functools import cache
from itertools import combinations_with_replacement

from numpy import base_repr


def solve():
    limit = 10**5
    width = len(base_repr(limit, 3))
    unit = 2 ** (width - 1)
    radix = 2 * width + 1

    @cache
    def value(s):
        if "0" not in s:
            return len(s) * unit

        lower, upper = [], []
        for i, digit in enumerate(s):
            t = (s[:i] + s[i + 1:]).lstrip("0")
            if digit == "1":
                lower.append(value(t))
            else:
                upper.append(value(t))

        lo, hi = max(lower), min(upper)
        step = unit
        while True:
            v = (lo // step + 1) * step
            if v < hi:
                return v
            step //= 2

    counts = Counter()
    for n in range(1, limit + 1):
        s = base_repr(n, 3)
        d = value(s.replace("2", "").lstrip("0"))
        heights = 0
        prefix = s.partition("1")[0]
        for block in prefix.split("0")[:-1]:
            heights = heights * radix + len(block)
        counts[d, heights, s.count("2") % 2] += 1

    papers = Counter()
    for (a, m), (b, n) in combinations_with_replacement(counts.items(), 2):
        x, h, p = a
        y, k, q = b
        ways = m * n if a != b else m * (m + 1) // 2
        papers[x + y, h + k, (p + q) % 2] += ways

    return sum(c * c for c in papers.values())


if __name__ == "__main__":
    print(solve())
