class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = {}
        def rob_mem(i):
            if i >= len(nums):
                return 0
            if i in mem:
                return mem[i]
            
            max_res = 0
            mem[i] = max(nums[i] + rob_mem(i+2), rob_mem(i+1))

            return mem[i]
        return rob_mem(0)