class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Fn to check palindrom first
        # check_palindrom(string) -> bool:

        # The idea:
        # Start with empty substring:
        # Try to add ajacent characters in:
        # 2 option:
        # Append to current string => Check whether it is palindrom? Not => prune. 
        # Reason: "aabb" => "aa" => "aab", "b",
        # create new substring (new char)
            # for each, apply dfs
        
        # base case stop when the index >= len(s):
            # check result and add to result list

        result = []

        def check_palindrom(string):
            left = 0
            right = len(string) - 1
            while left < right:
                if string[right] != string[left]:
                    return False
                right -=1
                left += 1
            return True
        
        def backtrack(subset, i):
            if i >= len(s):
                result.append(subset.copy())
                return
            
            # if not subset:
            #     subset.append(s[0])
            #     backtrack(subset, 1)
            # else:
                
            for j in range(i+1, len(s)+1):
                if check_palindrom(s[i: j]):
                    subset.append(s[i:j])
                    backtrack(subset, j)
                    subset.pop()

        
        backtrack([], 0)
        return result

            