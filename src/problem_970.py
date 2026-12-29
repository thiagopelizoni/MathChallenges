# Problem 970: https://projecteuler.net/problem=970

from mpmath import mp


def solve():
    n = 10**6
    digits = 8

    with mp.extradps(len(str(n)) + digits):
        z = 1 + mp.lambertw(-1 / mp.e, 1)
        shift = mp.floor(-n * z.real / mp.ln10)
        term = mp.exp(n * z + shift * mp.ln10) / z
        fraction = mp.mpf(2) / 3 + 2 * term.real
        return str(fraction).split(".")[1].replace("6", "")[:digits]


if __name__ == "__main__":
    print(solve())
