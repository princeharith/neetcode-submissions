class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        #backtracking solution
        #word1 = "monkeys"
        #                 i
        # #word2 = "moneys"
        #                j
        #insert, delete, or keep the same

        memo = {}

        def backtrack(index1, index2):
            if (index1, index2) in memo:
                return memo[(index1, index2)]
            if index1 == len(word1) and index2 == len(word2):
                return 0
            if index1 == len(word1):
                return len(word2) - index2
            if index2 == len(word2):
                return len(word1) - index1
            

            if word1[index1] == word2[index2]:
                no_action = backtrack(index1+1, index2+1)
                memo[(index1, index2)] = no_action
                # return no_action
            elif word1[index1] != word2[index2]:
                delete = backtrack(index1+1, index2)
                insert = backtrack(index1, index2+1)
                replace = backtrack(index1+1, index2+1)
                memo[(index1, index2)] = 1 + min(delete, insert, replace)
                # return 1 + min(delete, insert, replace)
            return memo[(index1, index2)]
        
        return backtrack(0,0)
        


        