class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remaining_map = {}
        for i in range(len(nums)):
            val = nums[i]
            if val in remaining_map:
                return [remaining_map[val], i]
            
            remaining_map[target-val] = i
        