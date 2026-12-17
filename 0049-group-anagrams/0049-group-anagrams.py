class Solution(object):
    def groupAnagrams(self, strs):
        check=[]
        for x in strs:
            new="".join(sorted(x))
            if new not in check:
                check.append(new)
        out=[[] for _ in range(len(check))]
        for x in strs:
            new="".join(sorted(x))
            for y in range(len(check)):
                if new==check[y]:
                    out[y].append(x)
        return out
        