class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj_list = defaultdict(list)
        for u,v,w in flights:
            #cost, destination airport
            adj_list[u].append((w, v))
        
        flights_to_this_airport = [float('inf')] * n

        #cost, airport, flights 
        min_heap = [(0,src,0)]
        cost = 0

       
        while min_heap:
            curr_cost, airport, flights_taken = heapq.heappop(min_heap)
            if airport == dst:
                return curr_cost

            if flights_taken >= flights_to_this_airport[airport]:
                continue
            
            flights_to_this_airport[airport] = flights_taken

            for cost, nei in adj_list[airport]:
                if flights_taken < (k + 1):
                    heapq.heappush(min_heap, (curr_cost+cost, nei, flights_taken+1))
        
        return -1




