class Solution:
    def isPalindrome(self, s):
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            left, right = left + 1, right - 1
        return True
    def partition(self, s: str) -> List[List[str]]:
        all_palindromes = []

        def split(left, right, palindromes):
            nonlocal all_palindromes

            n = len(s)

            if left == n:
                all_palindromes.append(palindromes)
                return
            if right >= n:
                return
            if s[left] == s[right] and self.isPalindrome(s[left:right+1]):
                split(
                    right+1, right+1,
                    palindromes+[s[left:right+1]])
            split(left, right+1, palindromes)
            
        split(0, 0, [])
        return all_palindromes