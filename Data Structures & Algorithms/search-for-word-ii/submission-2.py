class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        class TrieNode:
            def __init__(self):
                self.chars = [None] * 26
                self.endWord = False
        trie = TrieNode()
        ROW, COL = len(board), len(board[0])
        start_chars = set()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        
        for word in words:
            current = trie
            for i, c in enumerate(word):
                if i == 0:
                    start_chars.add(c)
                pos = ord(c) - ord("a")

                if not current.chars[pos]:
                    current.chars[pos] = TrieNode()
                current = current.chars[pos]
            current.endWord = True
        
        result = set()
        def dfs(r, c, visit, current, subset):
            # This will use dfs to explore and check whether the char in trie
            # If yes, add it to result
            if current.endWord:
                result.add("".join(subset))
                current.endWord = False
            # if not visit:

            
            
            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                if 0 <= new_r < ROW and 0 <= new_c < COL and not (new_r, new_c) in visit:
                    pos =  ord(board[new_r][new_c]) - ord("a")
                    if current.chars[pos]:
                        subset.append(board[new_r][new_c])
                        visit.add((new_r, new_c))
                        dfs(new_r, new_c, visit, current.chars[pos], subset)

                        visit.remove((new_r, new_c))
                        subset.pop()
                    


        
        for row in range(ROW):
            for col in range(COL):
                if board[row][col] in start_chars:
                    visit = set()
                    visit.add((row, col))
                    subset = []
                    subset.append(board[row][col])
                    pos =  ord(board[row][col]) - ord("a")
                    dfs(row, col, visit, trie.chars[pos], subset)
        return list(result)


