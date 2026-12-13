# Problem 884: https://projecteuler.net/problem=884

from bisect import bisect_right


def solve(limit=10**17):
    cubes = [1]
    sums = [0]

    def prefix(n):
        total = 0
        while n:
            i = bisect_right(cubes, n) - 1
            n -= cubes[i]
            total += sums[i] + n
        return total

    k = 2
    while k**3 <= limit:
        cube = k**3
        width = cube - cubes[-1]
        sums.append(sums[-1] + width + prefix(width))
        cubes.append(cube)
        k += 1

    return prefix(limit)


if __name__ == "__main__":
    print(solve())
