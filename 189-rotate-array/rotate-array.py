class Solution(object):
    def rotate(self, nums, k):
        length = len(nums)
        k %= length
        arr=[]
        i=0
        n=len(nums)-k
        for j in range(n,len(nums)):
            arr.append(nums[j])
        for i in range(0,n):
            arr.append(nums[i])
        nums[:] = arr
        return nums

        
        