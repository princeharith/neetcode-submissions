class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #got the count of each, in buckets
        counts = Counter(nums) #num, freq
        buckets = [[] for _ in range(len(nums)+1)] #one is a shallow copy?

        for num, freq in counts.items():
            buckets[freq].append(num)
        
        res = []
        for i in range(len(buckets)-1, -1, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        
            
        #len(nums) = 6
        #nums = [1,2,2,3,3,3]
        #counter = {1: 1, 2: 2, 3: 2}
        #buckets = [[], [1], [2,3], [], [], [], []]