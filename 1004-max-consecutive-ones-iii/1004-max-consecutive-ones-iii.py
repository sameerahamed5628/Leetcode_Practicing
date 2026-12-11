class Solution(object):
    def longestOnes(self, nums, k):
        maax=0
        left=0
        limit=k
        for right in range(len(nums)):
            if nums[right]==0:
                limit-=1
            while limit<0:
                if nums[left]==0:
                    limit+=1
                left+=1
            maax=max(maax,right-left+1)
        return maax