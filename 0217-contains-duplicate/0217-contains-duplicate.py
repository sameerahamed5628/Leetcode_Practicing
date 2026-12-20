class Solution(object):
    def containsDuplicate(self, nums):
        doop={}
        for x in nums:
            doop[x]=doop.get(x,0)+1
        for x in doop:
            if doop.get(x)>1:
                return True
        return False
        