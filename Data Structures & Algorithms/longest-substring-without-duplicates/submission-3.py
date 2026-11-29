class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        letters = defaultdict(int)
        index = 0
        max_length = 1
        for i in range(len(s)):
            letters[s[i]] += 1
            while index < i and (letters[s[i]] != 1 or letters[s[index]] > 1):
                letters[s[index]] -= 1
                index += 1
            max_length = max(max_length, i - index + 1)
        return max_length