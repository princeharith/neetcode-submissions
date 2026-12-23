class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        DIRECTIONS = [(-1,0), (0,1), (1,0), (0,-1)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c,0))

        while q:
            row, col, dist = q.popleft()
            for dr, dc in DIRECTIONS:
                nr, nc = row+dr, col+dc
                if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647):
                    grid[nr][nc] = dist + 1
                    q.append((nr, nc, dist+1))
        

            

        