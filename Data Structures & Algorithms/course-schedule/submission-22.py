class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True
        adj_list = defaultdict(list)

        for a, b in prerequisites:
            adj_list[a].append(b) #course: [prereqs]
        
        visited, visiting = set(), set()

        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            visiting.add(course)
            for nei in adj_list[course]:
                if not dfs(nei):
                    return False
            visiting.remove(course)
            visited.add(course)
            return True
        
        for course in range(numCourses):
            if course in visited:
                continue
            if not dfs(course):
                return False
        
        return True


        
        