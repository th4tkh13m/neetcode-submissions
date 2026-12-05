class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = {}
        def rob_mem(l, r):
            if l > r:
                return 0
            
            if (l, r) in mem:
                return mem[(l,r)]
            
            max_res = 0
            for i in range(l, r+1):
                # left_r = i - 1 if i - 2 > l
                # right_l = i + 2 if i + 2 
                max_res = max(max_res, nums[i] + rob_mem(l, i-2) + rob_mem(i+2,r))
            mem[(l,r)] = max_res
            return max_res
        return rob_mem(0, len(nums) - 1)