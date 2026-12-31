class Solution(object):
    def frequencySort(self, s):
        out=[]
        doop={}
        for x in s:
            doop[x]=doop.get(x,0)+1
        while doop:
            x=max(doop,key=doop.get)
            y=doop[x]
            for _ in range(y):
                out.append(x)
            del doop[x]
        return "".join(out)
            