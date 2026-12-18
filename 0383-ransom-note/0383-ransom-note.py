class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        if len(ransomNote)>len(magazine):
            return False
        one={}
        for x in ransomNote:
            one[x]=one.get(x,0)+1
        two={}
        for x in magazine:
            two[x]=two.get(x,0)+1
        for x in one:
            n=one.get(x)
            if two.get(x)<n:
                return False
        return True
        