class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL = len(board), len(board[0])
        start_char = word[0]
        direction = [(1,0), (-1,0), (0,1), (0,-1)]


        def backtrack(subset, r, c, visit):
            if "".join(subset) == word:
                return True
            if len(subset) >= len(word):
                return False
            

            # if board[r][c] == word[len(subset)]:
            #     # We start to find next char
            #     subset.append(board[r][c])
            for dr, dc in direction:
                new_r, new_c = r + dr, c + dc
                if 0 <= new_r < ROW and 0 <= new_c < COL and (new_r, new_c) not in visit and board[new_r][new_c] == word[len(subset)]:
                    subset.append(board[new_r][new_c])
                    visit.add((new_r, new_c))
                    result = backtrack(subset, new_r, new_c, visit)
                    visit.remove((new_r, new_c))
                    subset.pop()
                    if result:
                        return True
            # subset.pop()
            # else:
            #     return False
        
        start_points = []
        for r in range(ROW):
            for c in range(COL):
                if board[r][c] == start_char:
                    start_points.append((r,c))

        for r, c in start_points:
            visit = set()
            visit.add((r,c))
            result = backtrack([board[r][c]], r, c, visit)
            if result:
                return True
        return False           


        

        
