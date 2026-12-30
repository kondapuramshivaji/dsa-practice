class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in range(len(arr)):
            d[arr[i]]=d.get(arr[i],0)+1
        for el in arr:
            if d[el]==1:
                k-=1
                if k==0:
                    return el
        return "" 