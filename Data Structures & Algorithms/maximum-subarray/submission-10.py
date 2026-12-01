class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')
        curr_sum = 0
        #[2,-3,4,-2,2,1,-1,4]
        for num in nums:
            if curr_sum + num < num:
                curr_sum = num
            else:
                curr_sum += num
            max_sum = max(max_sum, curr_sum)
        
        return max_sum 
        

        