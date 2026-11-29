class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}

        def dfs(n):
            # print(n)
            if n < 2:
                return 0
            if n in memo:
                return memo[n]
            else:
                result =  min(dfs(n-1) + cost[n-1], dfs(n-2) + cost[n-2])
                memo[n] = result
                return result
        return dfs(len(cost))
            