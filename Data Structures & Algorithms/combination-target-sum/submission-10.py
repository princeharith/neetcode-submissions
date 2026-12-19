class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []

        def backtrack(index, curr_sum):
            if curr_sum == target:
                res.append(curr.copy())
                return
            if curr_sum > target or index == len(nums):
                return
            curr.append(nums[index])
            backtrack(index, curr_sum+nums[index])
            curr.pop()
            backtrack(index+1, curr_sum)

        backtrack(0, 0)
        return res

        # [2,5,6,9]
        # start = 1
        # curr = [2]
        