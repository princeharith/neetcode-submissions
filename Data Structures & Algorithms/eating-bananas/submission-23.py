import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #slowest rate (k bananas/hour) so all bananas are eaten
        #we have up to h hours
        #if bananas are done, can't move on to next pile

        # piles=[30,11,23,4,20]
        #hours_taken = 7
        # h = 6
        #l = 22
        #r = 23
        #k = 22

        l, r = 1, max(piles)
        min_k = max(piles)
        while l <= r:
            k = (l+r)//2
            hours_taken = 0

            for pile in piles:
                hours_taken += math.ceil(pile/k)
                #k is too slow
            if hours_taken > h:
                l = k + 1
            else:
                min_k = min(min_k, k)
                r = k - 1
        
        return min_k



            