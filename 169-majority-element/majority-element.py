class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        a=n//2
        d={

        }
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for key,val in d.items():
            if val>a:
                return key
        