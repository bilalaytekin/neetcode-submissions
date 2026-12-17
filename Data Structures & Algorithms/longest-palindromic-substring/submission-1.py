class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest_length = 0
        longest_palindrome = ""
        for i in range(n):
            left, right = i-1, i+1
            while 0 <= left < right < n and s[left] == s[right]:
                left, right = left-1, right+1
            
            if right-left-1 > longest_length:
                longest_palindrome = s[left+1:right]
                longest_length = len(longest_palindrome)

            left, right = i-1, i
            while 0 <= left < right< n and s[left] == s[right]:
                left, right = left-1, right+1
            
            if right-left-1 > longest_length:
                longest_palindrome = s[left+1:right]
                longest_length = len(longest_palindrome)

            left, right = i, i+1
            while 0 <= left < right< n and s[left] == s[right]:
                left, right = left-1, right+1
            
            if right-left-1 > longest_length:
                longest_palindrome = s[left+1:right]
                longest_length = len(longest_palindrome)
        return longest_palindrome