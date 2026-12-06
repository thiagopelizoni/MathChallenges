# Problem 851: https://projecteuler.net/problem=851

from sympy import Matrix, divisor_sigma, factorial, factorint
from sympy.discrete.convolutions import convolution_int


def tau_series(limit):
    series = [0] * limit
    j = 0
    while (index := j * (j + 1) // 2) < limit:
        series[index] = (-1) ** j * (2 * j + 1)
        j += 1

    for _ in range(3):
        series = convolution_int(series, series)[:limit]
    return [0] + series


def solve():
    degree = 6
    n = factorial(10_000, evaluate=False)
    mod = 10**9 + 7

    terms = [(2 * k - 1, j) for k in range(1, degree + 1) for j in range(degree - k + 1)]
    size = len(terms) + 1
    samples = range(1, size + 1)
    factors = factorint(n)
    tau = tau_series(max(size, max(factors)))

    def basis(m, tau_m):
        residue = m % mod
        row = []
        for s, j in terms:
            sigma = divisor_sigma(m, s) % mod
            row.append(pow(residue, j, mod) * sigma)
        return row + [tau_m]

    pairs = [0] + [2 * int(divisor_sigma(m)) for m in samples]
    products = [1]
    for _ in range(degree):
        products = convolution_int(products, pairs)[:size + 1]
    rows = Matrix([basis(m, tau[m]) for m in samples])
    weights = rows.inv_mod(mod) * Matrix(products[1:])

    tau_n = 1
    for p, e in factors.items():
        a, b = 0, 1
        step = pow(p, 11, mod)
        for _ in range(e):
            a, b = b, (tau[p] * b - step * a) % mod
        tau_n = tau_n * b % mod

    return int(weights.dot(basis(int(n.doit()), tau_n)) % mod)


if __name__ == "__main__":
    print(solve())
