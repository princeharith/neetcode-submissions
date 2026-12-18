class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        dp = [[0]*(n) for _ in range(m)]
        dp[m-1][n-1] = 1

        for r in range(m-1, -1, -1):
            for c in range(n-1, -1, -1):
                if r == m-1 and c == n-1:
                    continue
                down = dp[r+1][c] if r < m-1 else 0
                up = dp[r][c+1] if c < n-1 else 0
                dp[r][c] = down + up
        
        return dp[0][0]
        





        # def backtracking(r,c):
        #     if r < 0 or r >= m or c < 0  or c >= n:
        #         return 0
        #     if r == m-1 and c == n-1:
        #         return 1
            
        #     if (r,c) in memo:
        #         return memo[(r,c)]
        #     memo[(r,c)] = backtracking(r+1, c) + backtracking(r, c+1)
        #     return memo[(r,c)]
        
        # return backtracking(0,0)

        