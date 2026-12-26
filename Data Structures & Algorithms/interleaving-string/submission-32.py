class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        total_len = len(s1) + len(s2)
        if total_len != len(s3):
            return False
        memo = {}

        def backtrack(index1, index2):
            if (index1, index2) in memo:
                return memo[(index1, index2)]
            if index1 == len(s1) and index2 == len(s2):
                return True
            #take from s1
            take_s1, take_s2 = False, False
            if index1 < len(s1) and s1[index1] == s3[index1+index2]:
                take_s1 = backtrack(index1+1, index2)
            if index2 < len(s2) and s2[index2] == s3[index1+index2]:
                take_s2 = backtrack(index1, index2+1)
            memo[(index1, index2)] = take_s1 or take_s2
            return memo[(index1, index2)]
        
        return backtrack(0,0)
        