class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        neighbors = {i: [] for i in range(numCourses)}
        in_deg = {i: 0 for i in range(numCourses)}

        for course, preq in prerequisites:
            neighbors[preq].append(course)
            in_deg[course] += 1

        visited = set()
        visiting = set()
        stack = []
        def dfs(course):
            if course in visiting:
                # loop
                return False
            
            if course in visited:
                return True


            visiting.add(course)
            for neighbor in neighbors[course]:
                if not dfs(neighbor):
                    return False
            visiting.remove(course)
            visited.add(course)
            stack.append(course)
            return True
        
        for course in range(numCourses):
            # visiting.add(course)
            if not dfs(course):
                return []
        return stack[::-1]