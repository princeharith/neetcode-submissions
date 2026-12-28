class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_seen = dict()

        for i, char in enumerate(s):
            last_seen[char] = i

        # {
        #     x: [3]
        #     y: [4]
        #     z: [7]
        #     b: [9]
        #     i: [10]
        #     s: [11]
        #     l: [12]
        # }

        res = []
        curr_len = 0
        end = 0

        for index, char in enumerate(s):
            end = max(end, last_seen[char])
            curr_len += 1

            if index == end:
                res.append(curr_len)
                curr_len = 0
        
        return res
            


        
        