# Problem 871: https://projecteuler.net/problem=871

from collections import deque


def max_drift(to):
    indegree = [0] * len(to)
    for v in to:
        indegree[v] += 1

    leaves = deque(u for u, degree in enumerate(indegree) if degree == 0)
    matched = [False] * len(to)
    count = 0
    while leaves:
        u = leaves.popleft()
        v = to[u]
        if not matched[u] and not matched[v]:
            matched[u] = matched[v] = True
            count += 1
        indegree[v] -= 1
        if indegree[v] == 0:
            leaves.append(v)

    for start in range(len(to)):
        if not indegree[start]:
            continue
        u = start
        while not matched[u] and to[u] != start:
            u = to[u]

        run = 0
        while indegree[u]:
            indegree[u] = 0
            if matched[u]:
                count += run // 2
                run = 0
            else:
                run += 1
            u = to[u]
        count += run // 2

    return count


def solve():
    total = 0
    for i in range(1, 100 + 1):
        n = 10**5 + i
        to = [(x**3 + x + 1) % n for x in range(n)]
        total += max_drift(to)
    return total


if __name__ == "__main__":
    print(solve())
