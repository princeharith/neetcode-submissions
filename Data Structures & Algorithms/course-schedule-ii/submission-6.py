class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = defaultdict(list)
        for a,b in prerequisites:
            adj_list[a].append(b)
        
        visited = set()
        res = []
        visiting = set()

        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            visiting.add(course)
            for nei in adj_list[course]:
                if not dfs(nei):
                    return False
            
            visited.add(course)
            res.append(course)
            visiting.remove(course)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res
            