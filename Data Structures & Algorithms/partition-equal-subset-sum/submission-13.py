class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        target = sum(nums)//2

        memo = {}
        def backtrack(index, curr_sum):
            if index == len(nums) or curr_sum > target:
                return False
            if curr_sum == target:
                return True
            if (index, curr_sum) in memo:
                return memo[(index, curr_sum)]
            memo[(index, curr_sum)] = backtrack(index+1, curr_sum + nums[index]) or backtrack(index+1, curr_sum)
            return memo[(index, curr_sum)]
        
        return False if not backtrack(0,0) else True
        


        
        