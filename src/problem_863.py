# Problem 863: https://projecteuler.net/problem=863

from fractions import Fraction


def truncated_sum(limit, depth, d5, d6):
    base = d5 * d6
    layers = []
    for t in range(depth):
        products = [d5**a * d6**(t - a) for a in range(t + 1)]
        layers.append((base**(depth - t), products))

    total = 0
    for n in range(2, limit + 1):
        costs = [0] * (depth + 1)
        for weight, products in reversed(layers):
            costs = [
                weight * (product % n) + min(d6 * costs[a + 1], d5 * costs[a])
                for a, product in enumerate(products)
            ]
        total += costs[0]

    return Fraction(total, base**depth)


def solve():
    d5, d6 = 5, 6
    limit, places = 1000, 6
    scale = 10**places
    tail = Fraction(sum(range(limit)) * d5, d5 - 1)
    depth = 0
    while tail * scale >= 1:
        tail /= d5
        depth += 1

    while True:
        lower = truncated_sum(limit, depth, d5, d6)
        rounded = round(lower * scale)
        if rounded == round((lower + tail) * scale):
            whole, digits = divmod(rounded, scale)
            return f"{whole}.{digits:0{places}d}"
        tail /= d5
        depth += 1


if __name__ == "__main__":
    print(solve())
