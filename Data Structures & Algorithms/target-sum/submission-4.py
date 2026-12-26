class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        index = 0
        memo = {}
        
        def backtrack(index, curr_sum):
            if (index, curr_sum) in memo:
                return memo[(index, curr_sum)]
            if curr_sum == target and index == len(nums):
                return 1
            if index == len(nums):
                return 0
            #add
            add = backtrack(index+1, curr_sum+nums[index]) 
            subtract = backtrack(index+1, curr_sum-nums[index]) 
            memo[(index, curr_sum)] = add+subtract
            return memo[(index, curr_sum)]
        
        return backtrack(0,0)

        