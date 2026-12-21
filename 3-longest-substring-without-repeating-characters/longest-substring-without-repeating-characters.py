class Solution(object):
    def lengthOfLongestSubstring(self, s):
        window =set()
        m=0
        i=0
        j=0
        while(j<len(s)):
            if(s[j] not in window):
                window.add(s[j])
                m=max(m,len(window))
                j+=1
            else:
                window.remove(s[i])
                i += 1
        return m






        
        
        