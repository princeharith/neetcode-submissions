class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #get the number of rotten fruit + grid location and fresh fruit
        
        #BFS w queue (w initial rotten fruits)

        #keep track of minutes
        #pop from queue, check al directions -> if we hit a fresh fruit, mark as rotten,
        #add to our queue

        #we decrement the fresh fruit count in the queue

        #if fresh fruit count > 0, return -1

        #otherwise, we can return the time
        rows, cols = len(grid), len(grid[0])
        fresh_fruit = rotten_fruit = 0
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh_fruit += 1
                elif grid[r][c] == 2:
                    #rotten_fruit += 1
                    q.append((r,c))
        # if fresh_fruit == 0:
        #     return 0
        time = 0
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        while q and fresh_fruit > 0:
            for _ in range(len(q)):
                curr_row, curr_col = q.popleft()
                for dr, dc in directions:
                    nr, nc = curr_row+dr, curr_col+dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh_fruit -= 1
                        q.append((nr, nc))
            time += 1
        
        return -1 if fresh_fruit > 0 else time
                

        
            