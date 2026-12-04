class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def backtrack():
            if len(subset) == len(nums):
                result.append(subset.copy())

            
            for num in nums:
                if not num in subset:
                    subset.append(num)
                    backtrack()
                    subset.pop()
        backtrack()
        return result