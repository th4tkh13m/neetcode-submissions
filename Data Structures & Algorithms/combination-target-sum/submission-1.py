class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        # We start sorting, so that we can skip adjacent duplicate options
        # nums.sort()
        # prev_subset = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                return
            
            if sum(subset) == target:
                result.append(subset.copy())
                return
            
            if sum(subset) > target:
                return
            
            # if subset == prev_subset:
            #     return
            
            # Adding the number to subset
            # Also check whether the current subset is explored previously?
            subset.append(nums[i])
            # Prev subset = the one after added last round
            # prev_subset = subset.copy()
            # Continue exploring
            dfs(i)
            subset.pop()
            dfs(i+1)
        dfs(0)
        return result

            
            