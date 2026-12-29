# Problem 971: https://projecteuler.net/problem=971

from sympy import sieve


def periodic_count(p):
    e = (p - 1) // 5
    for a in range(2, p):
        w = pow(a, e, p)
        if w != 1:
            break

    step = {}
    z = 1
    for _ in range(5):
        step[z] = z * pow(1 + z, e, p) % p
        z = z * w % p

    image = set(step)
    for _ in range(len(step) - 1):
        image = {step[z] for z in image}

    return 1 + e * len(image)


def solve(n=10**8):
    return sum(periodic_count(p) for p in sieve.primerange(n + 1) if p % 5 == 1)


if __name__ == "__main__":
    print(solve())
