class Solution(object):
    def majorityElement(self, nums):
        maj=len(nums)/2
        doop={}
        for x in nums:
            doop[x]=doop.get(x,0)+1
        for x in doop:
            if doop.get(x)>maj:
                return x
        