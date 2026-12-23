class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        dp = [False] * (len(s)+1)
        dp[len(s)] = True

        for i in range(len(s)-1, -1, -1):
            for end in range(i, len(s)):
                if s[i:end+1] in words and dp[end+1]:
                    dp[i] = True
        
        return dp[0]

        

        # words = set(wordDict)
        # #find the split point
        # memo = {}

        # def backtrack(index):
        #     if index == len(s):
        #         return True
        #     if index in memo:
        #         return True
        #     for end in range(index, len(s)):
        #         if s[index:end + 1] in words and backtrack(end+1):
        #             memo[index] = True
        #             return True
        #     memo[index] = False
        #     return False
        
        # return backtrack(0)



        