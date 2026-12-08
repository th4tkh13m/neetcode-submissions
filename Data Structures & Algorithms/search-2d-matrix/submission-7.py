class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Since the matrix is non decreasing, we can use the index
        left = 0
        ROWS, COLS = len(matrix), len(matrix[0])
        right = ROWS * COLS - 1
        while left <= right:
            mid = left + (right - left) // 2
            r, c = mid // COLS, mid % COLS
            if target == matrix[r][c]:
                return True
            elif target < matrix[r][c]:
                right = mid - 1
            else:
                left = mid + 1
        return False