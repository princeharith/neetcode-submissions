class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curr_sum = 0
        res = []
        curr_list = []

        def backtrack(index, curr_sum):
            if index == len(nums) or curr_sum > target:
                return 
            if curr_sum == target:
                res.append(curr_list.copy())
                return 
            curr_list.append(nums[index])
            backtrack(index, curr_sum+nums[index])
            curr_list.pop()
            backtrack(index+1, curr_sum)
        
        backtrack(0, 0)
        return res
        