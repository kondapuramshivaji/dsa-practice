class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """"""
        b=s.copy()
        l=0
        for i in range(len(s)-1,-1,-1):
            s[l]=b[i]
            l+=1
        return s"""
        l=0
        r=len(s)-1
        while l<r:
            s[l],s[r]=s[r],s[l]
            l+=1
            r-=1
        return s    