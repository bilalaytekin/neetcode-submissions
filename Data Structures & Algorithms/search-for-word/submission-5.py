class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        directions = [(1,0), (0,1), (-1, 0), (0, -1)]
        def search(i, cell, seen):
            if i == len(word):
                return True
                
            x, y = cell
            if not(0 <= x < m and 0 <= y < n) or seen[x][y]:
                return False

            if board[x][y] == word[i]:
                seen[x][y] = 1
                for [dx, dy] in directions:
                    if search(i+1, (x+dx, y+dy), seen):
                        return True
                seen[x][y] = 0
            return False
            
        for i in range(m):
            for j in range(n):
                if search(0, (i, j), [[0 for _ in range(n)] for _ in range(m)]):
                    return True
        return False