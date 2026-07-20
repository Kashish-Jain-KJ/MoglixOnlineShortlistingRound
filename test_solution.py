from solution import Solution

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
    (")))))", 0)
]

solution = Solution()

for inputString, expectedOutput in testCases:
    actualOutput = solution.longestValidParentheses(inputString)

    print(
        f"Input: {inputString!r}, "
        f"Expected: {expectedOutput}, "
        f"Actual: {actualOutput}"
    )