# Problem 869: https://projecteuler.net/problem=869

from sympy import sieve


def total_score(primes, depth):
    if not primes:
        return 0
    if len(primes) == 1:
        return primes[0].bit_length() - depth

    bit = 1 << depth
    zeros = []
    ones = []
    for p in primes:
        if p < bit:
            continue
        if p & bit:
            ones.append(p)
        else:
            zeros.append(p)

    score = max(len(zeros), len(ones))
    return score + total_score(zeros, depth + 1) + total_score(ones, depth + 1)


def solve(limit=10**8):
    primes = list(sieve.primerange(limit + 1))
    return f"{total_score(primes, 0) / len(primes):.8f}"


if __name__ == "__main__":
    print(solve())
