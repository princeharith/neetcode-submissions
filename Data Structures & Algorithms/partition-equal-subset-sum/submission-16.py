class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        # nums=[1,2,3,4]

        if sum(nums) % 2 != 0:
            return False
        target = sum(nums)//2
        n = len(nums)
        dp = [[False] * (target+1) for _ in range(n+1)]
        
        for i in range(len(dp)):
            dp[i][target] = True
        
        
        for i in range(n-1, -1, -1):
            for curr in range(target-1, -1, -1):
                if curr+nums[i] <= target:
                    dp[i][curr] = dp[i+1][curr+nums[i]] or dp[i+1][curr]
                else:
                    dp[i][curr] = dp[i+1][curr]
        
        return dp[0][0]


        # memo = {}
        # def backtrack(index, curr_sum):
        #     if index == len(nums) or curr_sum > target:
        #         return False
        #     if curr_sum == target:
        #         return True
        #     if (index, curr_sum) in memo:
        #         return memo[(index, curr_sum)]
        #     memo[(index, curr_sum)] = backtrack(index+1, curr_sum + nums[index]) or backtrack(index+1, curr_sum)
        #     return memo[(index, curr_sum)]
        
        # return backtrack(0,0)
        


        
        