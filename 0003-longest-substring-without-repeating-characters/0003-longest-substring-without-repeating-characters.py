class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen=[]
        left=0
        maax=0
        longg=0
        for right in range(len(s)):
            x=s[right]
            while x in seen:
                seen.remove(s[left])
                left+=1
            seen.append(x)
            longg=max(longg,right-left+1)
        return longg


        