class Solution(object):
    def firstUniqChar(self, s):
        doop={}
        for x in s:
            doop[x]=doop.get(x,0)+1
        for x in range(len(s)):
            if doop[s[x]]==1:
                return x
        return -1