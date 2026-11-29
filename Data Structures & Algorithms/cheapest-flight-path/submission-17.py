class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj_list = defaultdict(list)
        for from_airport, to_airport, cost in flights:
            adj_list[from_airport].append((to_airport, cost))
        
        #we care about stops
        min_stops = [float('inf')] * n

        min_heap = [(0, src, 0)] #cost, airport, stops

        while min_heap:
            cost_to_get, curr_airport, stops = heapq.heappop(min_heap)

            if curr_airport == dst:
                return cost_to_get

            if stops > (k) or stops > min_stops[curr_airport]:
                continue

            

            min_stops[curr_airport] = stops
            

            for nei, cost in  adj_list[curr_airport]:
                heapq.heappush(min_heap, (cost_to_get+cost, nei, stops+1))
        
        return -1




