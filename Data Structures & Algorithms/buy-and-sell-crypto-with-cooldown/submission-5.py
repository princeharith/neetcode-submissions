class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def backtracking(i, holding):
            if i >= len(prices):
                return 0
            if (i, holding) in memo:
                return memo[(i, holding)]

            wait = backtracking(i+1, holding=holding)
            if not holding:
                #we can buy or wait 
                buy = -prices[i] + backtracking(i+1, holding=True)
                memo[(i, holding)] = max(buy, wait)
            else:
                sell = prices[i] + backtracking(i+2, holding=False)
                memo[(i, holding)] = max(sell, wait)
            return memo[(i, holding)]
            
            
        
        return backtracking(0, False)

        