class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        neighbors = {i: set() for i in range(n)}
        for start, end in edges:
            neighbors[start].add(end)
            neighbors[end].add(start)

        visit = set()

        def dfs(node, parent):
            for neighbor in neighbors[node]:
                if neighbor in visit:
                    if neighbor != parent:
                        return False
                    # return False

                
                if neighbor not in visit:
                    visit.add(neighbor)
                    if not dfs(neighbor, node):
                        return False
            return True
        tree = 0

        visit.add(0)
        if not dfs(0, -1):
            return False
                
        return len(visit) == n
        