# Problem 855: https://projecteuler.net/problem=855

from decimal import Context, Decimal
from math import factorial


def solve():
    rows, cols = 5, 8
    places = 10
    numerator = factorial(cols) ** rows * factorial(rows) ** cols
    denominator = factorial(rows * cols) ** 2
    area = Context(prec=places + 1).divide(Decimal(numerator), Decimal(denominator))
    return f"{area:.{places}e}"


if __name__ == "__main__":
    print(solve())
