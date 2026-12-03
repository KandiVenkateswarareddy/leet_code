class Solution(object):
    def commonFactors(self, a, b):
        f=[]
        for i in range(1,min(a,b)+1):
            if a%i==0 and b%i==0:
                f.append(i)
        return len(f)        