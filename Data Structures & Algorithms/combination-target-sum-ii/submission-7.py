class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        #candidates = [9,2,2,4,6,1,5]
        #either pick, or don't pick 
        #base case - >if sum is == target, we return
        res = []
        candidates.sort()

        def backtrack(i, curr_list, curr_sum):
            if curr_sum > target:
                return
            if curr_sum == target:
                res.append(curr_list.copy())
                return
            if i == len(candidates):
                return
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                curr_list.append(candidates[j])
                backtrack(j+1, curr_list, curr_sum+candidates[j])
                curr_list.pop()
            # curr_list.append(candidates[i])
            # backtrack(i+1, curr_list, curr_sum+candidates[i])
            # curr_list.pop()
            # backtrack(i+1, curr_list, curr_sum)
        backtrack(0, [], 0)
        return res

        