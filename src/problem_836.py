# Problem 836: https://projecteuler.net/problem=836


def solve():
    bold_words = (
        "affine plane "
        "radically integral local field "
        "open oriented line section "
        "jacobian "
        "orthogonal kernel embedding"
    )
    return "".join(word[0] for word in bold_words.split())


if __name__ == "__main__":
    print(solve())
