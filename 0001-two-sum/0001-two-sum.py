class Solution(object):
    def twoSum(self, nums, target):
        i=0
        out=[]
        while i<len(nums):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return i,j
                    
            i+=1
        return out
