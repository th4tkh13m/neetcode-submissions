class Solution:
    def rob(self, nums: List[int]) -> int:
        
        mem = {}
        def rob_mem(nums):
        # house rob:
        # rob amount at i = nums[i] + rob(nums[0:i-1] + nums[i+2:])
        # result = max(i) for i in possible house
        # We build bottom up
            if nums in mem:
                return mem[nums]
            if not nums:
                return 0
            if len(nums) < 3:
                mem[nums] = max(nums)
                return mem[nums]
            max_res = 0
            for i in range(len(nums)):
                left = nums[:i-1] if i > 0 else []
                right = nums[i+2:]
                max_res = max(max_res, nums[i] + rob_mem(tuple(left)) + rob_mem(tuple(right)))
            mem[nums] = max_res
            return max_res
        return rob_mem(tuple(nums))
        
        