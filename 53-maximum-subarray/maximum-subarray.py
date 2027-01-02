class Solution(object):
    def maxSubArray(self, nums):
        m=float('-inf')
        s=0
        for i in range(len(nums)):
            s=s+nums[i]
            m=max(m,s)
            if s<0:
                s=0
        return m
    
        