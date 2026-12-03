# Problem 832: https://projecteuler.net/problem=832


def paper_sum(n):
    base = 4
    size = 1
    while n > size:
        n -= size
        size *= base

    total = size * (size - 1) // 2
    digit_sum = sum(range(base))
    total += digit_sum * size * n

    place = 1
    while place < size:
        cycles, tail = divmod(n, base * place)
        zeros = cycles * place + min(tail, place)
        total += digit_sum * place * (n - zeros)
        place *= base

    return total


def solve():
    return paper_sum(10**18) % 1_000_000_007


if __name__ == "__main__":
    print(solve())
