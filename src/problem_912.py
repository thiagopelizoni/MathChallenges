# Problem 912: https://projecteuler.net/problem=912

def join(left, right):
    size, count, total, squares = left
    length, c, s, q = right
    squares += q + 2 * size * s + size**2 * c
    total += s + size * c
    return size + length, count + c, total, squares


def solve(n=10**16):
    blocks = []
    for width in range(3):
        size = 2**width
        odd = range(1, size, 2)
        blocks.append((size, len(odd), sum(odd), sum(i*i for i in odd)))

    while blocks[-1][0] <= n:
        a, b, c = blocks[-3:]
        blocks.append(join(join(c, b), a))

    prefix = (0, 0, 0, 0)
    for block in reversed(blocks):
        if prefix[0] + block[0] <= n + 1:
            prefix = join(prefix, block)

    return prefix[3] % (10**9 + 7)


if __name__ == "__main__":
    print(solve())
