class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Use hashmap to store already visited index and check for the remaining
        # If we match remaining in hashmap then bingo

        index_map = {}

        for i in range(len(nums)):
            current = nums[i]

            # check if in index map
            if current in index_map:
                return [index_map[current], i]
            
            remaining = target - current
            index_map[remaining] = i
            