class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp[i] = #the most you can rob up to (not including ith index)

        # dp[i] = nums + dp[i-2]
        dp = [0] * (len(nums)+1)

        dp[0] = 0
        dp[1] = nums[0]
        # nums = [1,1,3,3]
        # dp =   [0,1,1,4,0]
        for i in range(2, len(dp)):
            dp[i] = max(nums[i-1]+dp[i-2], dp[i-1])
        
        return dp[-1]

        