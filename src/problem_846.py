# Problem 846: https://projecteuler.net/problem=846

from math import isqrt

from networkx import Graph, simple_cycles
from sympy import sieve, sqrt_mod


def solve(n=10**6):
    beads = {1, 2}
    for p in sieve.primerange(3, n + 1):
        if p % 4 != 1:
            continue
        q = p
        while q <= n:
            beads.add(q)
            if 2 * q <= n:
                beads.add(2 * q)
            q *= p

    graph = Graph()
    for a in beads:
        stop = isqrt(a * n - 1) + 1
        for r in sqrt_mod(-1, a, all_roots=True):
            for x in range(a + r, stop, a):
                b = (x * x + 1) // a
                if b in beads:
                    graph.add_edge(a, b)

    return sum(sum(cycle) for cycle in simple_cycles(graph))


if __name__ == "__main__":
    print(solve())
