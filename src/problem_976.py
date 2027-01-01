# Problem 976: https://projecteuler.net/problem=976

from array import array


def solve(k=10**7, n=10**7):
    mod = 1234567891
    a = (n + 3) // 4
    b = (n + 1) // 4
    c = n - a - b

    fact = array("I", [1])
    for i in range(1, n + k + 1):
        fact.append(fact[-1] * i % mod)

    inv = array("I", [0]) * len(fact)
    inv[-1] = pow(fact[-1], -1, mod)
    for i in range(n + k, 0, -1):
        inv[i - 1] = inv[i] * i % mod

    def choose(m, r):
        if m < r:
            return 0
        return fact[m] * inv[r] % mod * inv[m - r] % mod

    even = 0
    mixed = 0
    for j in range(k // 2 + 1):
        even += choose(n + 2 * j - 1, 2 * j)
        r = k - 2 * j
        singles = choose(a + b + r - 2, r) if r else 1
        mixed += choose(c + j, j) * singles % mod

    paired = choose(c + b + k // 2, k // 2)
    if k % 2:
        mixed = -mixed
        if a != b:
            paired = 0

    return (even - (paired + mixed) * pow(2, -1, mod)) % mod


if __name__ == "__main__":
    print(solve())
