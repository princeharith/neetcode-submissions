class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #[0,1,2,3,4,5,6,7,8,9,10,11,12]

        #how many ways can we have amount 1?
            #coin 1, 1 way
        #how many wayts can we make amount 2:
            #coin 1, 1
        
        #how many ways can we make amount 5?
            #if coin is 1, , dp[amt-coin] + 1
        
        dp = [float('inf')] * (amount+1)
        dp[0] = 0

        for amt in range(len(dp)):
            for c in coins:
                if (amt - c) >= 0:
                    dp[amt] = min(dp[amt], dp[amt-c]+1)
        
        return dp[amount] if dp[amount] != float('inf') else -1
        
        
        