class Solution(object):
    def addDigits(self, num):
        n=num
        def re(n):
            s=0
            if n<10:
                return n
            while(n>0):
                r=n%10
                s=s+r
                n=n//10
            return re(s)
        return re(n)

        