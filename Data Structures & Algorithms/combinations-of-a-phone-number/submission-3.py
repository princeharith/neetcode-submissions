class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {
            '2': "abc",
            '3': "def",
            '4': "ghi",
            '5': "jkl",
            '6': "mno",
            '7': "pqrs",
            '8': "tuv",
            '9': "wxyz"
        }

        curr = []
        res = []

        if not digits:
            return []

        def backtrack(digit_index):
            if digit_index == len(digits):
                res.append(''.join(curr.copy()))
                return
            curr_string = mapping[digits[digit_index]]
            for i in range(len(curr_string)):
                curr.append(curr_string[i])
                backtrack(digit_index+1)
                curr.pop()
        
        backtrack(0)
        print(res)
        return res
        


        