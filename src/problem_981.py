# Problem 981: https://projecteuler.net/problem=981

from itertools import product


def solve():
    mod = 888888883
    cubes = [i**3 for i in range(88)]
    fact = [1]
    for n in range(1, 3 * cubes[-1] + 1):
        fact.append(fact[-1] * n % mod)

    def multinomial(x, y, z):
        d = fact[x] * fact[y] * fact[z] % mod
        return fact[x + y + z] * pow(d, -1, mod) % mod

    total = 0
    for parity in (0, 1):
        for x, y, z in product(cubes[parity::2], repeat=3):
            total += multinomial(x, y, z)
            if parity == 0:
                pairs = (x + y + z) // 2
                total += (-1)**pairs * multinomial(x // 2, y // 2, z // 2)

    return total * pow(2, -1, mod) % mod


if __name__ == "__main__":
    print(solve())
