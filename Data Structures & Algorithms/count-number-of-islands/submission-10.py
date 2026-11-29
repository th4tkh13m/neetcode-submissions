class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        result = 0

        def dfs(grid, i, j):
            if (0 <= i < ROWS) and (0 <= j < COLS) and grid[i][j] == "1":

                directions = [(1,0), (-1,0), (0,1), (0,-1)]

                grid[i][j] = "0"


                for dr, dc in directions:
                    new_row, new_col = i + dr, j + dc
                    dfs(grid, new_row, new_col)
            return

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    # Start masking the island to 0
                    result += 1
                    dfs(grid, row, col)
        return result

