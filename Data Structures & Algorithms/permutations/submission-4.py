class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #base case will be len(curr) == len(nums)

        res = []
        curr = []
        used = set()

        def backtrack():
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            for num in nums:
                if num in used:
                    continue
                used.add(num)
                curr.append(num)
                backtrack()
                used.remove(num)
                curr.pop()
        
        backtrack()
        return res
        
         

        