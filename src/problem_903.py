# Problem 903: https://projecteuler.net/problem=903

from sympy import sieve


def solve(n=10**6):
    mod = 10**9 + 7
    harmonic = swapped = 0
    pairs = [0]
    for k in range(1, n + 1):
        inv = pow(k, -1, mod)
        pairs.append((pairs[-1] + 2 * harmonic * inv) % mod)
        harmonic = (harmonic + inv) % mod
        if k % 2 == 0:
            swapped += inv

    fixed_pairs = n - harmonic
    for d, phi in enumerate(sieve.totientrange(1, n // 2 + 1), 1):
        fixed_pairs += phi * pairs[n // d] * pow(d * d, -1, mod)

    adjacent = (fixed_pairs - swapped) * pow(n * (n - 1), -1, mod) % mod
    slope = 0
    if n > 2:
        mean = (harmonic - 1) * pow(n - 1, -1, mod) % mod
        slope = (mean - adjacent) * pow(n - 2, -1, mod) % mod

    fact = 1
    twice_rank = 2
    for m in range(1, n):
        fact = fact * m % mod
        twice_rank += fact * m * (1 - adjacent - (m - 1) * slope)

    fact = fact * n % mod
    return twice_rank * fact**2 * pow(2, -1, mod) % mod


if __name__ == "__main__":
    print(solve())
