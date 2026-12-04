class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []


        def backtrack(string, total_paren, open_paren):
            if total_paren == n and open_paren == 0:
                result.append(string)
                return
            

            if total_paren > n or open_paren < 0:
                return

            # First branch: Open new (

            if total_paren < n:
                backtrack(string + "(", total_paren + 1, open_paren + 1)
            
            if open_paren > 0:
                backtrack(string + ")", total_paren, open_paren - 1)
        
        backtrack("", 0, 0)
        return result

