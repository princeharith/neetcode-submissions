class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # hand = [1,2,4,2,3,5,3,4]
        # [1,2,2,3,3,4,4,5]

        # {
        #     1:1
        #     2:2
        #     3:2
        #     4:2
        #     5:1
        # }
        
        counts = Counter(hand)
        for value in sorted(counts):
            while value in counts:
                for num in range(value, value+groupSize):
                    if num not in counts:
                        return False
                    counts[num] -= 1
                    if counts[num] == 0:
                        del counts[num]
        return True
