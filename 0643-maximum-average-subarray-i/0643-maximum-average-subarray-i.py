class Solution(object):
    def findMaxAverage(self, nums, k):
        count=0
        left=0
        for right in range(k):
            count+=nums[right]
        maax=count

        for right in range(k,len(nums)):
            count+=nums[right]-nums[left]
            left+=1
            maax=max(maax,count)
        return maax/float(k)