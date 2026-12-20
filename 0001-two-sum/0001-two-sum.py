class Solution(object):
    def twoSum(self, nums, target):
        out=[]
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    out.append(i)
                    out.append(j)
        return out