class Solution:
    def rob(self, nums: List[int]) -> int:
        # Take a look at first house in the list
        # Rob or skip?
        # If rob: Can rob from i + 2 to n - 2
        # If skip: Can rob from i + 1 to n-1
        mem = {}
        def rob_mem(i, last):
            if i >= len(nums):
                return 0
            if not last and i == len(nums) - 1:
                return 0
            
            if (i, last) in mem:
                return mem[(i, last)]
            
            mem[(i, last)] = max(nums[i] + rob_mem(i+2, last), rob_mem(i+1, last))
            return mem[(i, last)]
        
        return max(nums[0] + rob_mem(2, False), rob_mem(1, True))
        