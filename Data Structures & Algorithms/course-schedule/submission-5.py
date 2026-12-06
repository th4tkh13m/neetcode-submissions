class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        from collections import deque
        stack = []
        neighbors = {i: [] for i in range(numCourses)}
        in_degree = {i: 0 for i in range(numCourses)}
        
        # Two sets to separate active recursion path from completely finished nodes
        visiting = set()  # Currently on the DFS recursion stack (cycle if seen again)
        visited = set()   # Completely explored & verified cycle-free

        for course, preq in prerequisites:
            neighbors[preq].append(course)
            in_degree[course] += 1

        
            
        # def dfs(current_node):
        #     # 1. Cycle detected: node is still on the active recursion stack
        #     if current_node in visiting:
        #         return False
            
        #     # 2. Already completely verified in an earlier DFS path: safe to skip
        #     if current_node in visited:
        #         return True

        #     # Mark as currently being explored
        #     visiting.add(current_node)
            
        #     for neighbor in neighbors[current_node]:
        #         if not dfs(neighbor):
        #             return False

        #     # Done exploring all dependencies: move from 'visiting' to 'visited'
        #     visiting.remove(current_node)
        #     visited.add(current_node)
            
        #     # Post-order append gives topological order (prerequisites appear first)
        #     stack.append(current_node)
        #     return True

        # for course in range(numCourses):
        #     if not dfs(course):
        #         return False

        queue = deque([c for c, deg in in_degree.items() if deg == 0])

        while queue:
            course = queue.popleft()
            stack.append(course)
            for neighbor in neighbors[course]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)




        
        return len(stack) == numCourses