class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {k:[chr(ord('a')+3*(k-2)+i) for i in range(3)] for k in range(2, 10)}
        letters[7].append('s')
        letters[8] = ['t', 'u', 'v']
        letters[9] = ['w', 'x', 'y', 'z']

        digits = [ord(s) - ord('0') for s in digits]
        print(digits)

        combinations = []
        def combine(i, combination):
            nonlocal combinations
            if i == len(digits):
                if len(digits) > 0:
                    combinations.append(combination)
                return

            for letter in letters[digits[i]]:
                combine(i+1, combination+letter)
        combine(0, "")
        return combinations
