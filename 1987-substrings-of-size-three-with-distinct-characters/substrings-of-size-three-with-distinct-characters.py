class Solution(object):
    def countGoodSubstrings(self, s):
        c=0
        for i in range(len(s)-2):
            window=s[i:i+3]
            if len(set(window))==3:
                c+=1
        return c