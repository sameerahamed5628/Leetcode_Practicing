class Solution(object):
    def characterReplacement(self, s, k):
        doop={}
        count=0
        left=0
        for right in range(len(s)):
            x=s[right]
            doop[x]=doop.get(x,0)+1
            if doop[x]>count:
                count=doop[x]
            if (right-left+1)-count>k:
                doop[s[left]]-=1
                left+=1
        return len(s)-left

        