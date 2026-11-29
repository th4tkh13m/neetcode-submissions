class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []

        candidates.sort()
        def dfs(start_index, state):
            if sum(state) == target:
                # Match, add to result
                result.append(state.copy())
            elif sum(state) < target:
                # We have to explore more
                # looping thru possible candidates
                prev_state = state.copy()
                for i in range(start_index, len(candidates)):
                    # We don't allow explore prev index as it introduce dups          
                    state.append(candidates[i])
                    if state == prev_state:
                        state.pop()
                        continue
                    prev_state = state.copy()
                    # We explore next numbers as the num is only chosen at most once
                    dfs(i+1, state)

                    # Backtrack to explore next option
                    state.pop()
        dfs(0, [])
        return result