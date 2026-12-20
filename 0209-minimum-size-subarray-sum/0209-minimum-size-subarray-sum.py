class Solution(object):
    def minSubArrayLen(self, target, nums):
        count=0
        minn=float('inf')
        left=0
        for right in range(len(nums)):
            count+=nums[right]
            while count>=target:
                minn=min(minn,right-left+1)
                count-=nums[left]
                left+=1
        return 0 if minn==float('inf') else minn