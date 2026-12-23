# Problem 940: https://projecteuler.net/problem=940

from sympy import Matrix, eye, zeros


def solve():
    k = 50
    mod = 1_123_581_313
    n_step = Matrix([[0, 1], [3, 1]])
    m_step = eye(2) + n_step

    def power_sum(base):
        prev, curr = eye(2), base
        total = zeros(2)
        for _ in range(2, k + 1):
            prev, curr = curr, (prev * curr) % mod
            total += curr
        return total

    total = power_sum(m_step) * power_sum(n_step)
    return int(total[0, 1] % mod)


if __name__ == "__main__":
    print(solve())
