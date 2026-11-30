class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS = len(grid)
        COLS = len(grid[0])

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(r, c):
            q = deque()
            q.append((r,c))

            curr = 0
            while q:
                curr += 1
                for i in range(len(q)):
                    r, c = q.popleft()

                    for dr, dc in directions:
                        nr , nc = r + dr, c + dc

                        if 0 <= nr < ROWS and 0<= nc < COLS and grid[nr][nc] > curr:
                            grid[nr][nc] = min(grid[nr][nc], curr)
                            q.append((nr, nc))


                
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    bfs(r, c)

