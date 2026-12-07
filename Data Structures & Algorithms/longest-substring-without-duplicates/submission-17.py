class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Use a set of characters for the current window
        current_chars = set()
        longest_substring = 0
        left = 0
        for right in range(len(s)):
            # Check if whether s[right] in the set:
            # If yes, shrink the window until s[right] not in set
            while s[right] in current_chars:
                current_chars.remove(s[left])
                left += 1

            # Then add s[right] and continue moving forward
            current_chars.add(s[right])
            
            longest_substring = max(longest_substring, len(current_chars))
        return longest_substring
        