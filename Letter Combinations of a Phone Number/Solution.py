
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        keypad = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        result = []

        if not digits:
            return result

        def backtrack(index, current):

            # Base case: all digits processed
            if index == len(digits):
                result.append(''.join(current))
                return

            # Get letters for current digit
            letters = keypad[digits[index]]

            # Explore each possible letter
            for letter in letters:

                current.append(letter)

                # Move to next digit
                backtrack(index + 1, current)

                # Backtrack: remove last character
                current.pop()

        backtrack(0, [])

        return result
