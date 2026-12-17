class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest_length = 0
        longest_palindrome = ""

        def expand(left, right):
            nonlocal longest_length, longest_palindrome
            while 0 <= left < right < n and s[left] == s[right]:
                left, right = left-1, right+1
            
            if right-left-1 > longest_length:
                longest_palindrome = s[left+1:right]
                longest_length = len(longest_palindrome)
                
        for i in range(n):
            expand(i-1, i+1)
            expand(i-1, i)
            expand(i, i+1)
        return longest_palindrome