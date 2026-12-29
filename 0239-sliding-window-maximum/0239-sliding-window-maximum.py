class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        # d=[]
        # l=0
        # temp=[]
        # ans=0
        # for r in range(len(nums)):
        #     temp.append(nums[r])
        #     if r-l==k:
        #         temp.remove(nums[l])
        #         l+=1
        #     if r-l+1==k:
        #         ans=max(temp)
        #         d.append(ans)
        # return d 
        ans=[]
        d=deque()
        for r in range(len(nums)):
           
            if d and d[0]<=r-k:
                d.popleft()
            while d and nums[d[-1]]<nums[r]:
                d.pop()
            d.append(r)    
            if r>=k-1:
                ans.append(nums[d[0]])
        return ans                