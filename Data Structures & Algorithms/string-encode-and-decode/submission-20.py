class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for string in strs:
            res += str(len(string))
            res += '#'
            res += string
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            curr_string_len = int(s[i:j])
            res.append(s[j+1:j+curr_string_len+1])
            i = j+curr_string_len+1
        return res
            

