class Solution(object):
    def containsDuplicate(self, nums):
        d={

        }
        for i in range(len(nums)):
            if nums[i]in d:
                d[nums[i]]+=1
            else:
                d[nums[i]]=1
        for key,val in d.items():
            if val>=2:
                return True
        return False