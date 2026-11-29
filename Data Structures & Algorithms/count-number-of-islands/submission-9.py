class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        result = 0

        def dfs(grid, i, j):
            directions = [(1,0), (-1,0), (0,1), (0,-1)]

            grid[i][j] = "0"
            stack = [(i,j)]

            while stack:
                row, col = stack.pop()

                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc
                    if (0 <= new_row < ROWS) and (0 <= new_col < COLS) and grid[new_row][new_col] == "1":
                        grid[new_row][new_col] = "0"
                        stack.append((new_row, new_col))

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    # Start masking the island to 0
                    result += 1
                    dfs(grid, row, col)
        return result

