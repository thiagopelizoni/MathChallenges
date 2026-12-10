# Problem 868: https://projecteuler.net/problem=868


def solve(word="NOWPICKBELFRYMATHS"):
    n = len(word)
    if n <= 1:
        return 0

    pos = word.index(max(word))
    block = solve(word[:pos] + word[pos + 1:])
    if block % 2 == 0:
        pos = n - 1 - pos
    return block * n + pos


if __name__ == "__main__":
    print(solve())
