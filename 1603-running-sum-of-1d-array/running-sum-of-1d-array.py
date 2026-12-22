class Solution(object):
    def runningSum(self, nums):
        s=nums[0]
        for i in range(len(nums)):
            if i==0:
                nums[i]=nums[i]
            else:
                nums[i]=nums[i-1]+nums[i]
        return nums


        