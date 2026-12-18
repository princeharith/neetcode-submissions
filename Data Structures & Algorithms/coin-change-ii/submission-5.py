class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        dp = [[0]*(amount+1) for _ in range(n+1)]

        for i in range(n+1):
            dp[i][amount] = 1
            #i is the the remaning i coins, amount is 0
        
        for i in range(n-1, -1, -1):
            for s in range(amount-1, -1, -1):
                #skip
                dp[i][s] = dp[i+1][s]
                if s + coins[i] <= amount:
                    dp[i][s] += dp[i][s+coins[i]]
        
        return dp[0][0]
        
        # def backtrack(index, curr_sum):
        #     if curr_sum == amount:
        #         return 1
        #     if index == len(coins) or curr_sum > amount:
        #         return 0
            
        #     if (index, curr_sum) in memo:
        #         return memo[(index,curr_sum)]
            
        #     memo[(index, curr_sum)] = backtrack(index, curr_sum+coins[index]) + backtrack(index+1, curr_sum)
        #     return memo[(index,curr_sum)]
        
        # res = backtrack(0, 0)
        # return res
    
