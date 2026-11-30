class Solution:
    def solve(self, board: List[List[str]]) -> None:
        saved = set()

        ROWS = len(board)
        COLS = len(board[0])

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        q = deque()

        for r in range(ROWS):
            if board[r][0] == "O":
                q.append((r, 0))

            if board[r][-1] == "O":
                q.append((r, COLS-1))

        for c in range(COLS):
            if board[0][c] == "O":
                q.append((0, c))
            if board[ROWS-1][c] == "O":
                q.append((ROWS -1 , c))

        while q:
            r, c = q.popleft()
            saved.add((r, c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == "O" and (nr, nc) not in saved:
                    q.append((nr, nc))
                    saved.add((nr,nc))

        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r, c) not in saved:
                    board[r][c] = "X"



        
