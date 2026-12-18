class Solution(object):
    def isPalindrome(self, s):
        s=s.lower()
        pal=[]
        for x in s:
            if x.isalnum():
                pal.append(x)
        left=0
        right=len(pal)-1
        while left<=right:
            if pal[left]!=pal[right]:
                return False
            left+=1
            right-=1
        return True
        