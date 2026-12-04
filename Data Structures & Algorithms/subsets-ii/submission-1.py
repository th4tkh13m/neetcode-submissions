class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        subset = []

        def backtrack(i):
            if i >= len(nums):
                result.append(subset.copy())
                return

            subset.append(nums[i])
            backtrack(i+1)

            subset.pop()
            j = i + 1
            while j < len(nums) and nums[j] == nums[i]:
                j+= 1
            backtrack(j)
        backtrack(0)
        return result