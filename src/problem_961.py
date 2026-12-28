# Problem 961: https://projecteuler.net/problem=961

from itertools import product


def solve(digits=18):
    losing = {""}
    total = 0
    for n in range(1, digits + 1):
        for tail in product("0x", repeat=n - 1):
            s = "x" + "".join(tail)
            for i in range(n):
                move = s[:i] + s[i + 1:]
                if move.lstrip("0") in losing:
                    total += 9 ** s.count("x")
                    break
            else:
                losing.add(s)
    return total


if __name__ == "__main__":
    print(solve())
