class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # We can sort then do 2 pointers:
        n = len(nums)
        sorted_nums = sorted(nums)
        result = []

        for i in range(n):
            # If it is dup with prev value, skip
            if i >= 1 and sorted_nums[i] == sorted_nums[i-1]:
                continue
            
            left = i + 1
            right = n - 1

            while left < right:
                while left < right and sorted_nums[i] + sorted_nums[left] + sorted_nums[right] < 0:
                    left += 1
                while left < right and sorted_nums[i] + sorted_nums[left] + sorted_nums[right] > 0:
                    right -= 1
                
                while left < right and sorted_nums[i] + sorted_nums[left] + sorted_nums[right] == 0:
                    if left > i + 1 and sorted_nums[left] == sorted_nums[left - 1]:
                        left += 1
                    else:
                        result.append([sorted_nums[i], sorted_nums[left], sorted_nums[right]])
                        left += 1
                        right -= 1
                    
        return result
                

            