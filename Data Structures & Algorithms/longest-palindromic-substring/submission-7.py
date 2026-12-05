from functools import cache

class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        @cache
        def dp(l, r):
            if l >= r:
                return True

            return s[l] == s[r] and dp(l+1, r-1)

        for length in range(n, 0, -1):
            for l in range(n - length + 1):
                r = l + length - 1

                if dp(l, r):
                    return s[l:r+1]

        return ""