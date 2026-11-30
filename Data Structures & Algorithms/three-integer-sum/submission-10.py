class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        i = 0

        while i < len(nums)-2:
            if i > 0 and nums[i] == nums[i-1]:
                i += 1
                continue
            j, k = i + 1, len(nums) - 1
            while j < k:
                curr_sum = nums[i] + nums[j] + nums[k]
                if curr_sum == 0:
                    res.append((nums[i], nums[j], nums[k]))
                    while j < k and nums[j] == nums[j+1]:
                        j += 1
                    j += 1
                    k -= 1                                                            
                elif curr_sum > 0:
                    k -= 1
                else:
                    j += 1
            i += 1
        return res


        # [-1,0,1,2,-1,-4]
        #  i  j         k
        #  [-4,-1,-1,-1,0,5,5]
        #   i
        #                  k
            #           j           
            

        