class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        
        curr_idx = 0
        curr_gas = 0
        for i in range(len(gas)):
            curr_gas += gas[i]
            curr_gas -= cost[i]
            if curr_gas < 0:
                curr_gas = 0
                curr_idx = i + 1
        
        return curr_idx

        