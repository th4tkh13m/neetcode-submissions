class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        # We firstly compute the suffix 
        result = [0] * N
        suffix = 1
        for i in range(N-1, -1, -1):
            result[i] = suffix
            suffix = suffix * nums[i]
        # Then we can compute the result 1 time
        prefix = 1
        for i in range(N):
            result[i] = result[i] * prefix
            prefix = prefix * nums[i]
        return result