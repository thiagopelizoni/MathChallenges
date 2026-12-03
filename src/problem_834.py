# Problem 834: https://projecteuler.net/problem=834

from sympy import divisors, multiplicity


def solve(limit=1_234_567):
    prev_divisors = [1]
    prev_twos = 2
    total = 0

    for n in range(3, limit + 1):
        twos = 2 ** multiplicity(2, n)
        odd_divisors = divisors(n // twos)
        even_factor = twos * prev_twos

        for a in odd_divisors:
            for b in prev_divisors:
                d = a * b
                if d > n:
                    total += d - n

                d *= even_factor
                if d > n:
                    total += d - n

        prev_divisors, prev_twos = odd_divisors, twos

    return total


if __name__ == "__main__":
    print(solve())
