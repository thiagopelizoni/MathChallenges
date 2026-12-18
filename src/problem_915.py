# Problem 915: https://projecteuler.net/problem=915

from functools import cache
from itertools import accumulate, islice

from sympy import cycle_length


def orbit(mod, start=0):
    def step(x):
        y = (x - 1) ** 3 + 2
        if y < start:
            return y
        return start + (y - start) % mod

    period, first = next(cycle_length(step, 0))
    values = cycle_length(step, 0, values=True)
    return list(islice(values, first + period)), first, period


def blocks(n, lo=1):
    while lo <= n:
        q = n // lo
        hi = n // q
        yield lo, hi, q
        lo = hi + 1


@cache
def coprime_pairs(n):
    count = n * n
    for lo, hi, q in blocks(n, 2):
        count -= (hi - lo + 1) * coprime_pairs(q)
    return count


def solve(n=10**8):
    mod = 123456789
    outer, start, length = orbit(mod)
    inner, first, period = orbit(length, start)
    prefix = list(accumulate(outer[i] for i in inner))
    cycle_sum = prefix[-1] - prefix[first - 1]

    def partial(k):
        if k < first:
            return prefix[k]
        cycles, rest = divmod(k - first, period)
        return cycles * cycle_sum + prefix[first + rest]

    total = 0
    for lo, hi, q in blocks(n):
        total += (partial(hi) - partial(lo - 1)) * coprime_pairs(q)
    return total % mod


if __name__ == "__main__":
    print(solve())
