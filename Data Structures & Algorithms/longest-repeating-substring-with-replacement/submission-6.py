class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_map = [0] * 26

        # number replace = current window - count max freq char

        left = 0
        right = 0

        longest = 0
        n = len(s)
        while right < n:
            # check if current replacement is over, shrink
            freq_map[ord(s[right]) - ord("A")] += 1
            
            max_f = max(freq_map)
            while (right - left + 1) - max_f > k:
                freq_map[ord(s[left]) - ord("A")] -= 1
                left += 1
            
            
            longest = max(longest, right - left + 1)
            right += 1



        return longest