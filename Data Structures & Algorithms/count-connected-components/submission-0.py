class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        neighbors = {i: set() for i in range(n)}

        for start, end in edges:
            neighbors[start].add(end)
            neighbors[end].add(start)
        
        visit = set()
        # Start to do DFS on the graph
        # Loop over all nodes and do DFS, adding new neighbors to visit set
        # We also have to use the parent in DFS to avoid re-adding parents
        # If node already in visit, we say that it is already visited and skip
        # If not increase the num components count
        num_components = 0

        def dfs(current, prev):
            # print(current, neighbors[current])
            for neighbor in neighbors[current]:
                # print("CURRENT neighbor", neighbor)
                # If there is a loop, we will not continue
                if neighbor in visit and neighbor == prev:
                    continue
                if not neighbor in visit:
                    visit.add(neighbor)
                    # print(neighbor, current)
                    dfs(neighbor, current)
        
        for i in range(n):
            if i in visit:
                continue
            else:
                visit.add(i)
                dfs(i, -1)
                num_components += 1
            # print(visit)
        return num_components