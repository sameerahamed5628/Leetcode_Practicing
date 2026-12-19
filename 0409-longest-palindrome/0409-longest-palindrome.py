class Solution(object):
    def longestPalindrome(self, s):
        build={}
        for x in s:
            build[x]=build.get(x,0)+1
        count=0
        odd=False
        for x in build:
            n=build.get(x)
            count+=n//2*2
            if n%2==1:
                odd=True
        if odd:
            count+=1
        return count
