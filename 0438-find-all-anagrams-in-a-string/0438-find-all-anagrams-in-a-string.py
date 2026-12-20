class Solution(object):
    def findAnagrams(self, s, p):
        if len(s)<len(p):
            return []
        out=[]
        fix={}
        for x in p:
            fix[x]=fix.get(x,0)+1

        n=len(p)
        left=0
        doop={}
        for right in range(n):
            x=s[right]
            doop[x]=doop.get(x,0)+1
        if doop==fix:
            out.append(left)

        for right in range(n,len(s)):
            x=s[right]
            doop[x]=doop.get(x,0)+1
            back=s[left]
            doop[back]-=1
            if doop[back]==0:
                del doop[back]
            left+=1
            if doop==fix:
                out.append(left)
        return out