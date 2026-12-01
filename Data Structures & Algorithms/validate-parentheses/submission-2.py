class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in ['(', '[', '{']:
                stack.append(c)
            elif not stack or abs(ord(c) - ord(stack.pop())) > 2:
                return False
        return not stack