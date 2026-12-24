# Problem 943: https://projecteuler.net/problem=943

from itertools import combinations, count, repeat


def sequence(a, b):
    terms = [a] * a
    yield from terms
    x = b
    for i in count(1):
        run = [x] * terms[i]
        terms.extend(run)
        yield from run
        x = a + b - x


def expand(steps, count, offset):
    rows = []
    for start in range(len(steps)):
        state = start
        length = total = 0
        left = count
        while left:
            size, value, state = steps[state]
            length += size
            total += value
            left -= 1
            if state == start:
                copies, left = divmod(count, count - left)
                length *= copies
                total *= copies
        rows.append((length, total, offset + state))
    return rows


def prefix(a, b, n, levels):
    symbols = sorted((a, b))
    state = 0 if a < b else len(levels[-1][a]) - 1
    source = sequence(a, b)
    total = 0
    for table in reversed(levels):
        for x in source:
            size, value, end = table[x][state]
            if size == n:
                return total + value
            if size > n:
                break
            total += value
            n -= size
            state = end
        row, state = divmod(state, len(table[a]) // 2)
        source = repeat(symbols[row], x)


def solve():
    n = 22_332_223_332_233
    mod = 2_233_222_333
    total = 0
    for a, b in combinations(range(2, 224), 2):
        levels = [{a: [(1, a, 0)], b: [(1, b, 0)]}]
        scale = 2 * (a + b)
        while scale <= n:
            prev = levels[-1]
            width = len(prev[a])
            table = {}
            for x in (a, b):
                table[x] = expand(prev[a], x, width) + expand(prev[b], x, 0)
            levels.append(table)
            scale *= a + b

        total += prefix(a, b, n, levels)
        total += prefix(b, a, n, levels)
    return total % mod


if __name__ == "__main__":
    print(solve())
