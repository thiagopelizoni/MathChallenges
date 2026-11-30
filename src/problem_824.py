# Problem 824: https://projecteuler.net/problem=824

from array import array


def placements(n, k, p):
    mod = p * p
    fact = array("Q", [1])
    slope = array("I", [0])
    for i in range(1, p):
        slope.append((i * slope[-1] + fact[-1]) % p)
        fact.append(i * fact[-1] % mod)

    def factorial_parts(t):
        unit = 1
        blocks = 0
        while t:
            t, r = divmod(t, p)
            blocks += t
            unit = unit * (fact[r] + t * p * slope[r]) % mod
        return unit, blocks

    def choose(a, b):
        if b < 0 or b > a:
            return 0
        top, v = factorial_parts(a)
        left, w = factorial_parts(b)
        right, z = factorial_parts(a - b)
        power = v - w - z
        if power >= 2:
            return 0
        if power == 1:
            top *= p * fact[-1]
        return top * pow(left * right, -1, mod) % mod

    total = 0
    for j in range(k // n + 1):
        r = k - n * j
        a = n * (n - 2 * j) - r
        ways = choose(a, r) + choose(a - 1, r - 1)
        term = choose(n, j) * ways
        if n * j % 2:
            term = -term
        total = (total + term) % mod
    return total


def solve():
    return placements(10**9, 10**15, 10**7 + 19)


if __name__ == "__main__":
    print(solve())
