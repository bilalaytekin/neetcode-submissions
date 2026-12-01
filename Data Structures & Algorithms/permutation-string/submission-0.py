class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq1 = defaultdict(int)
        freq2 = defaultdict(int)
        for letter in s1:
            freq1[letter] += 1
        remaining = k = len(set(s1))
        left = right = 0
        while right < len(s2):
            freq2[s2[right]] += 1
            if freq2[s2[right]] == freq1[s2[right]]:
                remaining -= 1
                if remaining == 0:
                    return True
            while freq2[s2[right]] > freq1[s2[right]]:
                freq2[s2[left]] -= 1
                if freq2[s2[left]] == freq1[s2[left]] - 1:
                    remaining += 1
                left += 1
            right += 1
        return False
