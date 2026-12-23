class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        count1 = Counter(s1)
        count2 = {}
        p1 = 0
        # print(count1)
        # print(count2)

        # s1="ab"
        # s2="lecabee"
        #     p1
        #       p2
        p1 = 0
        for p2 in range(len(s2)):
            while p2-p1+1 > len(s1):
                count2[s2[p1]] -= 1
                if count2[s2[p1]] == 0:
                    del count2[s2[p1]]
                p1 += 1

            count2[s2[p2]] = count2.get(s2[p2], 0) + 1
            if count1 == count2:
                return True
        return False


       
