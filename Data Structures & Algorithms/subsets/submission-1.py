class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []


        def dfs(start, path):
            # We add the current copy of the subset to result
            result.append(path.copy())

            # We assume that our subset there is unique, we will have unique nums
            # And also we don't look back to that num when it is already added
            for i in range(start, len(nums)):
               path.append(nums[i])
               # explore
               dfs(i+1, path)
               # Backtrack to do the option without i + 1
               path.pop() 

        dfs(0, [])
        return result