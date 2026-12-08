# Problem 857: https://projecteuler.net/problem=857

from itertools import combinations, product

from sympy import Mod, factorial
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_pow_mod


def colorings(size, colors):
    edges = {edge: i for i, edge in enumerate(combinations(range(size), 2))}
    triangles = [
        (edges[a, b], edges[a, c], edges[b, c])
        for a, b, c in combinations(range(size), 3)
    ]
    count = 0
    for paint in product(colors, repeat=len(edges)):
        if not any(paint[i] == paint[j] == paint[k] for i, j, k in triangles):
            count += 1
    return count


def solve(n=10**7):
    mod = 10**9 + 7
    colors = ("green", "brown")
    max_size = 1 + len(colors) * (3 - 1)
    coeffs = []
    for size in range(1, max_size + 1):
        inv = pow(int(factorial(size)), -1, mod)
        coeffs.append(colorings(size, colors) * inv % mod)

    terms = [1]
    for _ in range(1, len(coeffs)):
        value = sum(a * b for a, b in zip(coeffs, reversed(terms)))
        terms.append(value % mod)

    characteristic = [1] + [-a % mod for a in coeffs]
    remainder = gf_pow_mod([1, 0], n, characteristic, mod, ZZ)
    normalized = sum(a * b for a, b in zip(reversed(remainder), terms))
    scale = int(Mod(factorial(n, evaluate=False), mod))
    return int(normalized * scale % mod)


if __name__ == "__main__":
    print(solve())
