# Problem 893: https://projecteuler.net/problem=893

from io import BytesIO
from math import isqrt
from urllib.request import urlopen

import numpy as np
from PIL import Image
from scipy.ndimage import find_objects, label


def match_costs():
    url = "https://projecteuler.net/resources/images/0893_DigitDiagram.jpg?1714876316"
    with urlopen(url) as response:
        image = np.asarray(Image.open(BytesIO(response.read())), dtype=int)

    ink = (image < image.max()).any(axis=2)
    red = image[:, :, 0] - image[:, :, 1]
    heads = red > red.max() / 2

    costs = []
    for row, in find_objects(label(ink.any(axis=1))[0]):
        for col, in find_objects(label(ink[row].any(axis=0))[0]):
            _, count = label(heads[row, col])
            if count:
                costs.append(count)

    *digits, zero, plus, times = costs
    return [zero, *digits], plus, times


def solve():
    n = 10**6
    digits, plus, times = match_costs()
    p = [0] * (n + 1)
    for i in range(1, n + 1):
        p[i] = p[i // 10] + digits[i % 10]

    for a in range(isqrt(n), 1, -1):
        cost = p[a] + times
        for b in range(a, n // a + 1):
            p[a * b] = min(p[a * b], cost + p[b])

    m = np.array(p, dtype=np.int8)
    while True:
        old = m.copy()
        c = min(digits)
        while 2 * c + plus < m.max():
            for a in np.flatnonzero(m == c):
                target = m[a + 1:]
                np.minimum(target, m[1:-a] + (c + plus), out=target)
            c += 1
        if np.array_equal(m, old):
            return int(m.sum())


if __name__ == "__main__":
    print(solve())
