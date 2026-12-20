class Solution(object):
    def sortColors(self, nums):
        red=0
        white=0
        blue=0
        for x in nums:
            if x==0:
                red+=1
            elif x==1:
                white+=1
            else:
                blue+=1
        for i in range(len(nums)):
            if i<red:
                nums[i]=0
            elif i<red+white:
                nums[i]=1
            else:
                nums[i]=2
        return nums