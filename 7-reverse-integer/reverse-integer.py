class Solution(object):
    def reverse(self, x):
        if x < 0:
            sign = -1  
        else:
            sign=1
        x = abs(x)
        rev = 0
        
        while x > 0:
            r = x % 10
            if rev > 214748364 or (rev == 214748364 and r > 7):
                return 0
            rev = (rev * 10) + r
            x = x // 10
            
        return sign * rev
