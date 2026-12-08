class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # This is similar, but we do dynamic window. 
        # Firstly move right until all the elem count matches, t, then start shrinking.
        #  Before each shrink, check if the shrink affect the elem count of t in that window.

        left = 0
        min_window = ""
        current_min_len = float("inf")
        char_count_t = {}
        for c in t:
            char_count_t[c] = char_count_t.get(c, 0) + 1
        need = set(char_count_t.keys())
        have = set()
        char_count_s = {}
        for right in range(len(s)):
            char_count_s[s[right]] = char_count_s.get(s[right], 0) + 1
            if len(need) and s[right] in need and char_count_s[s[right]] >= char_count_t[s[right]]:
                need.remove(s[right])
                have.add(s[right])
            
            while len(need) == 0:
                if current_min_len > right - left + 1:
                    current_min_len = right - left + 1
                    min_window = s[left: right+1]
                if not s[left] in have or char_count_s[s[left]] - 1 >= char_count_t[s[left]]:
                # print(s[left], char_count_s)
                # # Start to shrink left
                # while :
                #     print(s[left])
                    char_count_s[s[left]] -= 1
                    left += 1
                else:
                    break
                    

                
        return min_window



