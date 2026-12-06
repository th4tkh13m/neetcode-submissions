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
        for node in range(n):
            if node in visit:
                continue
            else:
                visit.add(node)
                if not dfs(node, node):
                    return False
                tree += 1
        return tree == 1
        