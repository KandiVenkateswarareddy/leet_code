class Solution(object):
    def removeElement(self, nums, val):
        l=0
        for i in range(0,len(nums)):
            if nums[i]!=val:
                nums[l]=nums[i]
                l+=1
        return l