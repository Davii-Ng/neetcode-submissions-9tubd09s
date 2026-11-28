class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board or not word: return False

        ROWS = len(board)
        COLS = len(board[0])
        ans = False
        n = len(word)

        directions = [(1,0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c, i, visited):
            nonlocal ans

            if i == n-1 and board[r][c] == word[-1]:
                ans = True
                return
            
            visited.add((r, c))

            for dr, dc, in directions:
                nr, nc = r + dr, c + dc

                if 0  <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                    if board[nr][nc] == word[i+1]:
                        
                        dfs(nr, nc , i+1, visited)
            
            visited.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    dfs(r, c, 0, set()) 

        return ans 