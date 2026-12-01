class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dp = [False] * len(nums)
        dp[0] = True
         

        for i in range(len(dp)):
            for j in range(i):
                if dp[j] and j + nums[j] >= i:
                    dp[i] = True
        
        return dp[-1]
            


        