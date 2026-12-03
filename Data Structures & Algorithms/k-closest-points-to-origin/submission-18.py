class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #got all the points
        #heapify O(n)?

        #Oklogn for the pop

        def get_euclidean_distance(point):
            return ((point[0]**2) + (point[1]**2))**.5
        
        min_heap = []
        for point in points:
            min_heap.append((get_euclidean_distance(point), point))
        heapq.heapify(min_heap)
        res = []
        for _ in range(k):
            distance, point = heapq.heappop(min_heap)
            res.append(point)
        
        return res

        