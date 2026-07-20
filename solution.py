class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # -1 acts as the boundary before the string begins.
        indexStack = [-1]
        maxLength = 0

        for currentIndex, currentCharacter in enumerate(s):
            if currentCharacter == '(':
                # Store the index of an unmatched opening parenthesis.
                indexStack.append(currentIndex)
            else:
                # Try to match the current closing parenthesis.
                indexStack.pop()

                if not indexStack:
                    # Current ')' is unmatched, so it becomes
                    # the new invalid boundary.
                    indexStack.append(currentIndex)
                else:
                    # Valid substring starts after indexStack[-1].
                    currentLength = currentIndex - indexStack[-1]
                    maxLength = max(maxLength, currentLength)
        return maxLength


if __name__ == "__main__":
    solution = Solution()

    inputString = input("Enter the parentheses string: ")
    result = solution.longestValidParentheses(inputString)

    print("Length of longest valid parentheses substring:", result)