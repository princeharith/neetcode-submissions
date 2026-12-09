class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # [2,2,2,4]
        #  i
        #      i
        candidates.sort()
        res = []
        def backtrack(i, curr_list, curr_sum):
            if curr_sum == target:
                res.append(curr_list.copy())
                return
            if curr_sum > target or i == len(candidates):
                return
            curr_list.append(candidates[i])
            backtrack(i+1, curr_list, curr_sum+candidates[i])
            curr_list.pop()
            while i < len(candidates)-1 and candidates[i] == candidates[i+1]:
                i += 1
            backtrack(i+1, curr_list, curr_sum)
        
        backtrack(0, [], 0)
        return res
            
            

             


        # curr = [2,]

               
        
        
         

        