# Problem 839: https://projecteuler.net/problem=839


def sequence(n):
    s = 290797
    for _ in range(n):
        yield s
        s = s * s % 50515093


def moves(bowls):
    blocks = []
    ans = 0
    for i, total in enumerate(bowls):
        ans -= i * total
        size = 1
        while blocks:
            left, count = blocks[-1]
            if (left + count - 1) // count <= total // size:
                break
            blocks.pop()
            total += left
            size += count
        blocks.append((total, size))

    start = 0
    for total, size in blocks:
        q, r = divmod(total, size)
        end = start + size
        ans += q * (start + end - 1) * size // 2
        ans += r * (2 * end - r - 1) // 2
        start = end

    return ans


def solve():
    return moves(sequence(10**7))


if __name__ == "__main__":
    print(solve())
