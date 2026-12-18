class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        
        def backtrack(index, curr_sum):
            if curr_sum == amount:
                return 1
            if index == len(coins) or curr_sum > amount:
                return 0
            
            if (index, curr_sum) in memo:
                return memo[(index,curr_sum)]
            else:
                memo[(index, curr_sum)] = backtrack(index, curr_sum+coins[index]) + backtrack(index+1, curr_sum)
                return memo[(index,curr_sum)]
        
        res = backtrack(0, 0)
        return res