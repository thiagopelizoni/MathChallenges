# Problem 842: https://projecteuler.net/problem=842

from collections import Counter, defaultdict
from math import comb, factorial

from sympy import ZZ, cyclotomic_poly, isprime, primitive_root
from sympy.polys.rings import ring


def intersection_counts(n):
    order = 2 * n
    p = n * n
    p += (1 - p) % order
    while not isprime(p):
        p += order

    z = pow(int(primitive_root(p)), (p - 1) // order, p)
    powers = [pow(z, j, p) for j in range(n + 1)]
    s = [(powers[j] + powers[n - j]) % p for j in range(n)]
    inv = [0] + [pow(v, -1, p) for v in s[1:]]

    r, x = ring("x", ZZ)
    phi = r.from_dict(cyclotomic_poly(order, polys=True).as_dict())
    sine = [x**j + x**(n - j) for j in range(n)]

    counts = Counter()
    for d in range(2, n // 2 + 1):
        buckets = defaultdict(list)
        for a in range(1, d):
            left = s[a] * inv[d - a] % p
            for b in range(d + 1, n):
                key = left * s[b] * inv[b - d] % p
                buckets[key].append((a, b))

        orbit = n // 2 if 2 * d == n else n
        for chords in buckets.values():
            if len(chords) == 1:
                counts[2] += orbit
                continue

            groups = []
            for a, b in chords:
                num = sine[a] * sine[b]
                den = sine[d - a] * sine[b - d]
                for i, (u, v, m) in enumerate(groups):
                    if not (num * v - den * u) % phi:
                        groups[i] = u, v, m + 1
                        break
                else:
                    groups.append((num, den, 2))

            for _, _, m in groups:
                counts[m] += orbit

    return {m: count // m for m, count in counts.items()}


def solve():
    total = 0
    mod = 10**9 + 7
    for n in range(3, 60 + 1):
        for m, points in intersection_counts(n).items():
            for k in range(2, m + 1):
                cycles = 2**(k - 1) * factorial(n - k - 1)
                total += points * comb(m, k) * (-1)**k * (k - 1) * cycles
    return total % mod


if __name__ == "__main__":
    print(solve())
