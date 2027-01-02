from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
            
        t = 0
        q = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2 and not visited[r][c]:
                    visited[r][c] = True
                    q.append((r, c))

        while fresh > 0 and q:
            n = len(q)
            for _ in range(n):
                r, c = q.popleft()
                    
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and grid[nr][nc] == 1
                        and not visited[nr][nc]
                    ):
                        visited[nr][nc] = True
                        q.append((nr, nc))
                        fresh -= 1
            
            t += 1

        return t if fresh == 0 else -1