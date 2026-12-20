class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen={}
        for i in range(len(nums)):
            x=nums[i]
            if x in seen:
                if i - seen[x]<=k:
                    return True
            seen[x]=i
        return False