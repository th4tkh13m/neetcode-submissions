class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window
        left = 0
        right = 0
        n = len(s)
        char_set = set()

        longest = 0
        while right < n:
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            
            char_set.add(s[right])
            right += 1

            longest = max(longest, len(char_set))
        
        return longest

        