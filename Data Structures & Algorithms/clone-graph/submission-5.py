"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #first clone every node
        #then, point the node to the cloned neighbors
        if not node:
            return None
        old_to_copy = {}
        q = deque([node])
        visited = set()
        while q:
            curr_node = q.popleft()
            if curr_node in visited:
                continue
            visited.add(curr_node)
            old_to_copy[curr_node] = Node(curr_node.val)
            for nei in curr_node.neighbors:
                q.append(nei)
        
        for old in old_to_copy:
            old_to_copy[old].neighbors = []
            for nei in old.neighbors:
                new_neighbor = old_to_copy[nei]
                old_to_copy[old].neighbors.append(new_neighbor)
        
        return old_to_copy[node]
        
        

        