class Solution(object):
    def missingNumber(self, nums):
        nums.sort()
        if nums[0]!=0:
            return 0
        for x in range(len(nums)-1):
            if nums[x+1]!=nums[x]+1:
                return nums[x]+1
        return len(nums)  
        