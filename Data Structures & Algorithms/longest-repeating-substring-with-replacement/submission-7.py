class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # We determine whether we use k depends of frequency of the chars
        # We have a substring, max freq char => replace num = substring len - max freq.
        # If replace num > k, we shrink until the replace num = k
        freq_count = [0] * 26

        # because only 26 characters
        left = 0
        # this is the window
        longest = 0
        for right in range(len(s)):
            # if the right - left + 1 - max freq > k: shrink the left and reduce the count of those chars
            # Now we start to add new right char:
            freq_count[ord(s[right]) - ord("A")] += 1
            # update longest
            max_freq = max(freq_count)
            
            while right - left + 1 - max_freq > k:
                freq_count[ord(s[left]) - ord("A")] -= 1
                left += 1
                max_freq = max(freq_count)
            
            longest = max(longest, right - left + 1)
            
        
        return longest

