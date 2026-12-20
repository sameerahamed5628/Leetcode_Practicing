class Solution(object):
    def searchInsert(self, nums, target):
        left=0
        right=len(nums)-1
        while left<=right:
            mid=(left+right)//2
            x=nums[mid]
            if x==target:
                return mid
            elif x<target:
                left=mid+1
            else:
                right=mid-1
        return left