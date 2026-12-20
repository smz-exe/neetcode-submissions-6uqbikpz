class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        islands = 0
        res = 0

        def mark_island(sr: int, sc: int) -> None:
            visited[sr][sc] = True
            stack = [(sr, sc)]

            while stack:
                r, c = stack.pop()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr
                        and nr  <rows
                        and 0 <= nc
                        and nc < cols
                        and not visited[nr][nc]
                        and grid[nr][nc] == "1"
                    ):
                        visited[nr][nc] = True
                        stack.append((nr, nc))
            
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not visited[r][c]:
                    mark_island(r, c)
                    res += 1
        
        return res
