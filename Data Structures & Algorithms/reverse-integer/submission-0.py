class Solution:
    def reverse(self, x: int) -> int:
        y = int(str(x)[::-1]) if int(x) > 0 else -int(str(x).replace('-', '')[::-1])
        return y if y >= -2147483648 and y <= 2147483648 else 0