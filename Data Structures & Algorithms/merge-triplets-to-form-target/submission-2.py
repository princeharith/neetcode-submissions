class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        curr_triplet = [0,0,0]
        for a,b,c in triplets:
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            curr_triplet = [max(curr_triplet[0], a), max(curr_triplet[1], b), max(curr_triplet[2], c)]
        
        return curr_triplet == target

        