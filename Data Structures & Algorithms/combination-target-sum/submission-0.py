class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(start, state):
            if sum(state) == target:
                result.append(state.copy())
            elif sum(state) > target:
                return
            # else:
            for i in range(start, len(nums)):
                state.append(nums[i])
                dfs(i, state)
                state.pop()
        dfs(0, [])
        return result