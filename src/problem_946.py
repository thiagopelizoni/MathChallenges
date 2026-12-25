# Problem 946: https://projecteuler.net/problem=946

from sympy import sieve


def solve():
    a, b, c, d = 2, 3, 3, 2
    left = 10**8
    total = 0

    for p in sieve:
        for k, run in ((2, 1), (1, p)):
            seen = {}
            while run:
                a, b = k * a + b, a
                c, d = k * c + d, c
                run -= 1

                while c and d and a // c == b // d:
                    total += a // c
                    a, b, c, d = c, d, a % c, b % d
                    left -= 1
                    if left == 0:
                        return total

                state = a, b, c, d
                if state in seen:
                    prev_run, prev_left, prev_total = seen[state]
                    period = prev_run - run
                    emitted = prev_left - left
                    cycles = min(run // period, (left - 1) // emitted)
                    run -= cycles * period
                    left -= cycles * emitted
                    total += cycles * (total - prev_total)
                else:
                    seen[state] = run, left, total


if __name__ == "__main__":
    print(solve())
