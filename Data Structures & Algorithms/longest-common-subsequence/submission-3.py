class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        lcs = [[0 for _ in text2] for _ in text1]
        lcs[-1][-1] = 1 if text1[-1] == text2[-1] else 0
        def explore(x, y):
            if x == len(text1) or y == len(text2):
                return 0
            if lcs[x][y]:
                return lcs[x][y]
            if text1[x] == text2[y]:
                lcs[x][y] = 1 + explore(x+1, y+1)
            else:    
                lcs[x][y] = max(
                    explore(x+1, y),
                    explore(x, y+1),
                )
            return lcs[x][y]
        return explore(0, 0)