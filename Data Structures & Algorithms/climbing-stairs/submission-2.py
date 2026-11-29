class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(n):
            if n == 2:
                return 2
            if n == 1:
                return 1
            if n < 1:
                return 0
            if n in memo:
                return memo[n]
            
            result = dfs(n-1) + dfs(n-2)
            memo[n] = result
            return result
        return dfs(n)