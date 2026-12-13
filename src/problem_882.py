# Problem 882: https://projecteuler.net/problem=882

def solve():
    n = 10**5
    unit = 2 ** n.bit_length()
    values = [0]
    total = 0

    for i in range(1, n + 1):
        bits = bin(i)[2:]
        left = 0
        right = None
        for j, bit in enumerate(bits):
            rest = bits[:j] + bits[j + 1:]
            v = values[int(rest or '0', 2)]
            if bit == '1':
                left = max(left, v)
            elif right is None or v < right:
                right = v

        step = unit
        value = (left // step + 1) * step
        while right is not None and value >= right:
            step //= 2
            value = (left // step + 1) * step

        values.append(value)
        total += i * value

    return (total + unit - 1) // unit


if __name__ == "__main__":
    print(solve())
