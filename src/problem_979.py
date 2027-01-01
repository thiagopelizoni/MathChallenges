# Problem 979: https://projecteuler.net/problem=979

import networkx as nx
import numpy as np


def solve():
    degree = 7
    half = 20 // 2
    graph = nx.wheel_graph(degree + 1)
    ring = list(range(1, degree + 1))

    for _ in range(1, half):
        shared = range(len(graph), len(graph) + len(ring))
        for i, v in enumerate(ring):
            graph.add_edge(v, shared[i - 1])
            graph.add_edge(v, shared[i])

        outer = []
        for v, w in zip(ring, shared):
            for _ in range(degree - graph.degree(v)):
                child = len(graph)
                graph.add_edge(v, child)
                outer.append(child)
            outer.append(w)
        nx.add_cycle(graph, outer)
        ring = outer

    adj = nx.to_scipy_sparse_array(graph, dtype=np.int64)
    paths = np.zeros(len(graph), dtype=np.int64)
    paths[0] = 1
    for _ in range(half):
        paths = adj @ paths
    return int(paths @ paths)


if __name__ == "__main__":
    print(solve())
