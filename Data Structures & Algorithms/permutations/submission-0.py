class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def dfs(state):
            if len(set(state)) == len(nums):
                result.append(state.copy())

            else:
                for i in range(len(nums)):
                    if nums[i] not in state:
                        state.append(nums[i])
                        dfs(state)
                        state.pop()
        dfs([])
        return result