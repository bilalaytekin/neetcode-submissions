class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        letters = set()
        index = 0
        max_length = 1
        for i in range(len(s)):
            while index < i and s[i] in letters:
                letters.remove(s[index])
                index += 1
            max_length = max(max_length, i - index + 1)
            letters.add(s[i])
        return max_length