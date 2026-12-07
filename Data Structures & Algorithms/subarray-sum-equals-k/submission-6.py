class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count_map = {0: 1}
        running_count = 0
        res = 0

        for i in range(len(nums)):
            running_count += nums[i]
            if running_count-k in count_map:
                res += count_map[running_count-k]
            count_map[running_count] = count_map.get(running_count,0) +1
        
        return res

        