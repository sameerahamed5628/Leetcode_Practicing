class Solution(object):
    def isAnagram(self, s, t):
        one={}
        for x in s:
            one[x]=one.get(x,0)+1
        two={}
        for y in t:
            two[y]=two.get(y,0)+1
        if one==two:
            return True
        else:
            return False