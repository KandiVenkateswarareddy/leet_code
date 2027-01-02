class Solution(object):
    def minSubArrayLen(self, target, nums):
        l=0
        r=0
        m=float("inf")
        s=0
        
        for r in range(r,len(nums)):
            s=s+nums[r]
            while s>=target:
                m=min(m,r-l+1)
                s-=nums[l]
                l+=1
        return 0 if m==float("inf") else m

        