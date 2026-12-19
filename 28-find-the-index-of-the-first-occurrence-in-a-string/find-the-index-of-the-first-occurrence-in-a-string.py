class Solution(object):
    def strStr(self, haystack, needle):
        n=len(needle)
        i=0
        j=i+n-1
        while(j<len(haystack)):
            if haystack[i:j+1]==needle:
                return i
            i+=1
            j+=1
        return -1

