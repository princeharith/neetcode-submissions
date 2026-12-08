class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = [i for i in range(len(edges)+1)]
        size = [1] * (len(edges)+1)
        def find(a):
            while par[a] != a:
                a = par[a]
            return a
        
        def union(a, b):
            par_a, par_b = find(a), find(b)
            if par_a == par_b:
                return False
            if size[par_a] < size[par_b]:
                par_a, par_b = par_b, par_a

            size[par_a] += size[par_b]
            par[par_b] = par_a
            return True
        
        for a,b in edges:
            if not union(a,b):
                return [a,b]
        
        