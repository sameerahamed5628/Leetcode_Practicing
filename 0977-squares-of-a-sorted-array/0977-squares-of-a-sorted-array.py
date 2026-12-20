class Solution(object):
    def sortedSquares(self, nums):
        for x in range(len(nums)):
            sqr=nums[x]*nums[x]
            nums[x]=sqr
        nums.sort()
        return nums