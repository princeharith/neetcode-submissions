class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        top, bottom = 0, len(matrix)-1
        def bin_search(nums):
            l, r = 0, len(nums)-1
            while l <= r:
                mid = (l+r)//2
                if nums[mid] == target:
                    return True
                if target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            return False

        while top <= bottom:
            mid = (top+bottom)//2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                return bin_search(matrix[mid])
            elif target < matrix[mid][0]:
                bottom -= 1
            else:
                top += 1
        
      
        
        return False

            

        