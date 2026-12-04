class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        subset = []

        def backtrack(i, current_sum):
            if i >= len(nums):
                return
            if current_sum == target:
                result.append(subset.copy())
                return
            if current_sum > target:
                return
            
            subset.append(nums[i])
            backtrack(i, current_sum + nums[i])
            subset.pop()
            backtrack(i+1, current_sum)

        backtrack(0, 0)
        return result
