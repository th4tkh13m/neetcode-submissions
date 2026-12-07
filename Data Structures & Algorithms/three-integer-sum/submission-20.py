class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # We firstly sort the list
        # Then keep 1 pointer over the array
        # Do another 2 pointers on the right of first pointer
        # Check for dup:
        # For the first pointer:
        # Check if nums[i] == nums[i] - 1 => Skip
        # Similar for second pointer
        result = []

        nums.sort()
        N = len(nums)
        for i in range(N):
            # Check if dup for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            # Continue do 2 pointers
            left, right = i + 1, N - 1
            while left < right:
                # check if dup for left
                if left - 1 > i and nums[left] == nums[left-1]:
                    left += 1
                    continue
                # Start working
                if nums[i] + nums[left] + nums[right] == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                if nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                
                if nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
        return result
