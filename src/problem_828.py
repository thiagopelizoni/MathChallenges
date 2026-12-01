# Problem 828: https://projecteuler.net/problem=828
from itertools import combinations
from urllib.request import urlopen


def minimum_score(target, numbers):
    groups = []
    for size in range(1, len(numbers) + 1):
        for group in combinations(range(len(numbers)), size):
            groups.append((sum(numbers[i] for i in group), group))

    reachable = {}
    for score, group in sorted(groups):
        if len(group) == 1:
            values = {numbers[group[0]]}
        else:
            values = set()
            for size in range(1, len(group)):
                for left in combinations(group[1:], size):
                    right = tuple(i for i in group if i not in left)
                    for a in reachable[left]:
                        for b in reachable[right]:
                            values.add(a + b)
                            values.add(a * b)
                            if a != b:
                                values.add(abs(a - b))
                            if a % b == 0:
                                values.add(a // b)
                            if b % a == 0:
                                values.add(b // a)
        if target in values:
            return score
        reachable[group] = values
    return 0


def solve():
    url = "https://projecteuler.net/resources/documents/0828_number_challenges.txt"
    modulus = 1005075251
    total = 0
    with urlopen(url, timeout=5) as challenges:
        for n, line in enumerate(challenges, 1):
            target, entries = line.decode().split(":")
            numbers = list(map(int, entries.split(",")))
            score = minimum_score(int(target), numbers)
            total = (total + pow(3, n, modulus) * score) % modulus
    return total


if __name__ == "__main__":
    print(solve())
