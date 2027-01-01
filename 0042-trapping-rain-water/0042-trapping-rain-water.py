class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        lmax=[0]*n
        rmax=[0]*n
        ans=0
        lmax[0]=height[0]
        for i in range(1,n):
            lmax[i]=max(height[i],lmax[i-1])
        rmax[n-1]=height[n-1]
        for i in range(n-2,-1,-1):
            rmax[i]=max(height[i],rmax[i+1])
        for i in range(n):
            ans+=min(lmax[i],rmax[i])-height[i]
        return ans