class Solution:
    def reverse(self, x: int) -> int:
        # y = int(str(x)[::-1]) if int(x) > 0 else -int(str(x).replace('-', '')[::-1])
        # return y if y >= -2**31 and y <= 2**31 else 0
        '''
        res > MAX / 10 or res < MIN / 10, return 0. If res == MAX / 10 and the current digit is greater than MAX % 10, return 0. If res == MIN / 10 and the current digit is less than MIN % 10, return 0. Otherwise, append the digit to res and continue. 
        '''
        # y=list(str(abs(x)))
        # y.reverse()
        # z=int(''.join(y))

        # if abs(z)>(2**31):
        #     return 0
        # elif x >= 0:
        #     return z
        # else:
        #     return -z


        MAX = 2**31-1
        MIN = -2**31
        res = 0

        while x:
            digit = int(math.fmod(x,10))
            x = int(x/10)
 
            if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
                return 0
            if res < MIN // 10 or (res == MIN // 10 and digit < MIN % 10):
                return 0
            res = (res*10) + digit
        
        return res

