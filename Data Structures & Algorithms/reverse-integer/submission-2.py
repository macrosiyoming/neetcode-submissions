class Solution:
    def reverse(self, x: int) -> int:
        # y = int(str(x)[::-1]) if int(x) > 0 else -int(str(x).replace('-', '')[::-1])
        # return y if y >= -2**31 and y <= 2**31 else 0

        y=list(str(abs(x)))
        y.reverse()
        z=int(''.join(y))

        if abs(z)>(2**31):
            return 0
        elif x >= 0:
            return z
        else:
            return -z