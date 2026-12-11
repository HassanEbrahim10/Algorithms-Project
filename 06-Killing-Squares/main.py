from killing_squares import breakAllSquares


def run_tests() -> None:
    test_sizes = [1, 2, 3]
    for n in test_sizes:
        removed = breakAllSquares(n)
        print(f"n = {n}: remove {len(removed)} toothpicks -> {removed}")


if __name__ == "__main__":
    run_tests()
