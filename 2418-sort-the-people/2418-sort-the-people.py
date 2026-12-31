class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        d={}
        l=[]
        for i in range(len(names)):
            d[heights[i]]=names[i]
        heights.sort(reverse=True)
        for h in heights:
            l.append(d[h])
        return l    