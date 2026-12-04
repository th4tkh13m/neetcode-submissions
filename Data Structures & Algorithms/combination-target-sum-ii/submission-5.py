class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []
        candidates.sort()
        def backtrack(i, current_sum):
            if current_sum == target:
                result.append(subset.copy())
                return
            if i >= len(candidates) or current_sum > target:
                return


            subset.append(candidates[i])
            backtrack(i+1, current_sum + candidates[i])
            subset.pop()
            j = i + 1
            while j < len(candidates) and candidates[j] == candidates[i]:
                j+=1

            backtrack(j, current_sum)
        
        backtrack(0,0)

        return result