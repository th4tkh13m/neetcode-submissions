class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()


        prev_subset = None
        subset = []

        def dfs(i, current_sum):
            # print(subset)
            if sum(subset) == target:
                result.append(subset.copy())
                return
            if sum(subset) > target:
                return
            if i >= len(candidates):
                return
            
            if subset in result:
                return

            subset.append(candidates[i])
            dfs(i+1, current_sum + candidates[i])
            
            subset.pop()
            while i < len(candidates) - 1 and candidates[i+1] == candidates[i]:
                i += 1
                continue
            dfs(i+1, current_sum)

        dfs(0, 0)
        return result