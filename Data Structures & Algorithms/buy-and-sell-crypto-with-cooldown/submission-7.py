class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0]*2 for _ in range(n+2)]
        #0 is buy, 1 is sell
        #dp[i][holding]
        for i in range(n-1, -1, -1):
            dp[i][0] = max(-prices[i] + dp[i+1][1], dp[i+1][0])
            dp[i][1] = max(prices[i] + dp[i+2][0], dp[i+1][1])
        return dp[0][0]

        #memo = {}
        # def backtracking(i, holding):
        #     if i >= len(prices):
        #         return 0
        #     if (i, holding) in memo:
        #         return memo[(i, holding)]

        #     wait = backtracking(i+1, holding=holding)
        #     if not holding:
        #         #we can buy or wait 
        #         buy = -prices[i] + backtracking(i+1, holding=True)
        #         memo[(i, holding)] = max(buy, wait)
        #     else:
        #         sell = prices[i] + backtracking(i+2, holding=False)
        #         memo[(i, holding)] = max(sell, wait)
        #     return memo[(i, holding)]
            
            
        
        # return backtracking(0, False)

        