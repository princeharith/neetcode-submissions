class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        first_seen = {0: 1} #mapping the index we have first seen this prefix
        curr = 0
        res = 0

        for idx, num in enumerate(nums):
            curr += num

            if curr - k in first_seen:
                res += first_seen[curr-k]
                

            if curr not in first_seen:
                first_seen[curr] = 1
            else:
                first_seen[curr] +=  1


        return res
        #2,-1,1,2
        #first_seen = {0: 1, 2: 1, 1: 1,    }
        # curr = 0
        #