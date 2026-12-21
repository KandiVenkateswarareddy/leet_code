class Solution(object):
    def findMaxAverage(self, nums, k):
        curr=sum(nums[:k])
        m=curr
        i=k
        while (i<len(nums)):
            curr=curr+nums[i]-nums[i-k]
            m=max(curr,m)
            i+=1
        return m/float(k)
            


     


        