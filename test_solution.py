from solution import Solution


def runTests() -> None:
    testCases = [
        ("", 0),
        ("(", 0),
        (")", 0),
        ("()", 2),
        ("(()", 2),
        (")()())", 4),
        ("((()))", 6),
        ("()()", 4),
        ("()(())", 6),
        ("(()())", 6),
        ("()(()", 2),
        ("(((((", 0),
        (")))))", 0),
    ]

    solution = Solution()

    for inputString, expectedOutput in testCases:
        actualOutput = solution.longestValidParentheses(inputString)

        assert actualOutput == expectedOutput, (
            f"Failed for {inputString!r}: "
            f"expected {expectedOutput}, got {actualOutput}"
        )

    print("All test cases passed.")


if __name__ == "__main__":
    runTests()