class Solution:
    def subsetsWithDup(self, candidates: List[int]) -> List[List[int]]:
        res = []
        curr = []
        # curr_sum = 0
        candidates.sort()

        def backtrack(start, curr_sum):
            # if curr_sum == target:
            #     res.append(curr.copy())
            #     return
            # if curr_sum > target or start > len(candidates):
            #     return
            res.append(curr.copy())
            for j in range(start, len(candidates)):
                if j > start and candidates[j] == candidates[j-1]:
                    continue
                curr.append(candidates[j])
                backtrack(j+1, curr_sum+candidates[j])
                curr.pop()
        backtrack(0, 0)
        return res
        