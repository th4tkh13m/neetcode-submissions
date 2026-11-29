class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        def dfs(start, path):
            # Add if it satisfy:
            if path not in result:
                result.append(path.copy())
            prev = path.copy()
            for i in range(start, len(nums)):
                

                # if prev == path:
                #     continue
                # else:
                path.append(nums[i])
                dfs(i+1, path)
                    # prev = path.copy()
                path.pop()

        dfs(0, [])
        return result