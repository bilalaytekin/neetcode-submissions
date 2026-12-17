class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_dict = set(wordDict)
        n = len(s)

        doable = [0]*n

        for i in range(n-1, -1, -1):
            right = i+1
            while right <= n:
                if s[i:right] in word_dict and (right == n or doable[right]):
                    doable[i] = 1
                right += 1
        
        return doable[0] != 0