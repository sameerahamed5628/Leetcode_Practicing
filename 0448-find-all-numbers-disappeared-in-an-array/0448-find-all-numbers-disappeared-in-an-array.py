class Solution(object):
    def findDisappearedNumbers(self, nums):
        n=len(nums)
        doop={}
        for x in range(n+1):
            doop[x]=doop.get(x,0)+1
        for x in nums:
            if x in doop:
                del doop[x]
        out=[]
        for x in doop:
            out.append(x)
        out.remove(0)
        return out
                