class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 2 pointers:
        # left and right
        # left: 0
        # right : last char
        # while loop when left < right:
        # if face non alpha => skip
        left = 0
        right = len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True