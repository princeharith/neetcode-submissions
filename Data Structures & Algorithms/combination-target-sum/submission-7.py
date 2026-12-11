class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        [2,5,6,9]

        res = [] 
        curr = []
        curr_sum = 0
        def backtrack(index, curr_sum):
            if curr_sum == target:
                res.append(curr.copy())
                return
            if index == len(nums) or curr_sum > target:
                return 
            
            curr.append(nums[index])
            backtrack(index, curr_sum+nums[index])
            curr.pop()
            backtrack(index+1, curr_sum)
        
        backtrack(0, 0)
        return res
            
        