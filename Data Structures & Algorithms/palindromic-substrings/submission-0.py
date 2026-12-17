class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0

        def expand(left, right):
            nonlocal count
            while 0 <= left <= right < n and s[left] == s[right]:
                left, right = left-1, right+1
                count += 1
            
        for i in range(n):
            expand(i, i)
            expand(i-1, i)
        return count