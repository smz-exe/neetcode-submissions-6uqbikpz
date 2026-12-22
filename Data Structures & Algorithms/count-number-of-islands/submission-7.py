from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def bfs(r: int, c: int) -> None:
            q = deque()
            visited[r][c] = True
            q.append((r, c))

            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (
                        nr < 0
                        or nr >= rows
                        or nc < 0
                        or nc >= cols
                        or visited[nr][nc] is True
                        or grid[nr][nc] == "0"
                    ):
                        continue
                    
                    q.append((nr, nc))
                    visited[nr][nc] = True

        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not visited[r][c]:
                    bfs(r, c)
                    islands += 1
        
        return islands
                
        