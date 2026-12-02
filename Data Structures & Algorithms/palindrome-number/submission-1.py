class Solution:
    def isPalindrome(self, x: int) -> bool:
        y = int(str(x)[::-1]) if x > 0 else 0
        if (x == y and x > 0 and y > 0) or x == 0:
            return True
        else:
            return False