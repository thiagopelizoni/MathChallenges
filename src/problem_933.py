# Problem 933: https://projecteuler.net/problem=933

from itertools import count

import numpy as np


def nim_table(size):
    table = np.empty((size, size), dtype=int)
    columns = [set() for _ in range(size)]
    for row in table:
        used = set()
        for j, column in enumerate(columns):
            value = next(k for k in count() if k not in used and k not in column)
            row[j] = value
            used.add(value)
            column.add(value)
    return table


def solve():
    W, H = 123, 1234567
    grundy = [np.zeros(1, dtype=int)]
    nim = nim_table(1)
    total = 0

    for w in range(2, W + 1):
        n = max(map(len, grundy))
        assert 2 * n <= H
        rows = np.array([np.pad(g, (0, n - len(g)), mode="edge") for g in grundy])
        if rows.max() >= len(nim):
            nim = nim_table(2 * len(nim))

        pairs = nim[rows[:w // 2], rows[::-1][:w // 2]]
        tail = H - 2 * n + 1
        for i, pair in enumerate(pairs, 1):
            freq = np.bincount(pair[:-1])
            wins = freq @ freq
            matches = np.flatnonzero(pair[:-1] == pair[-1])
            wins += 2 * (H - n - matches).sum()
            wins += tail * (tail + 1) // 2
            total += int(wins) * (1 if 2 * i == w else 2)

        d = pairs.T.copy()
        permanent = np.zeros(len(nim) + 1, dtype=bool)
        row = [0]
        for h in range(2, 2 * n + 1):
            start = max(0, h - n)
            if start:
                permanent[nim[d[start - 1], d[-1]]] = True
            seen = permanent.copy()
            top = d[start:h // 2]
            bottom = d[h - 1 - h // 2:h - 1 - start][::-1]
            seen[nim[top, bottom]] = True
            row.append(seen.argmin())

        while len(row) > 1 and row[-2] == row[-1]:
            row.pop()
        grundy.append(np.array(row))

    return total


if __name__ == "__main__":
    print(solve())
