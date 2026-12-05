class Solution:
    def longestPalindrome(self, s: str) -> str:
        res, resLen = "", 0
        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    res = s[l:r+1]
                    resLen = r - l + 1 
                
                l -= 1
                r += 1
            l, r = i, i
            if l - 1 >= 0 and s[l-1] == s[r]:
                l-=1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    res = s[l:r+1]
                    resLen = r - l + 1 
                
                l -= 1
                r += 1
            l, r = i, i
            if r+1 <len(s) and s[r+1] == s[l]:
                r+=1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    res = s[l:r+1]
                    resLen = r - l + 1 
                
                l -= 1
                r += 1
        return res
