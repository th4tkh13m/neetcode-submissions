class Solution:
    def rob(self, nums: List[int]) -> int:
        mem = {}

        def rob_mem(l: int, r: int) -> int:
            if (l, r) in mem:
                return mem[(l, r)]
            if l > r:
                return 0
            if r - l + 1 < 3:
                mem[(l, r)] = max(nums[l:r+1])
                return mem[(l, r)]

            max_res = 0
            for i in range(l, r + 1):
                max_res = max(max_res, nums[i] + rob_mem(l, i - 2) + rob_mem(i + 2, r))
            mem[(l, r)] = max_res
            return max_res

        return rob_mem(0, len(nums) - 1)