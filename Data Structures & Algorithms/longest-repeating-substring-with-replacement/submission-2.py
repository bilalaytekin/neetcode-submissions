class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        left = right = max_length = 0
        seen = defaultdict(int)
        while right < n:
            seen[s[right]] += 1
            if max(seen.values()) < right - left + 1 - k:
                max_length = max(right-left, max_length)
                seen[s[left]] -= 1
                left += 1
            right += 1
        return max(right - left, max_length)