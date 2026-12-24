class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def first():
            ans=-1
            l=0
            r=len(nums)-1
            while l<=r:
                mid=l+(r-l)//2
                if nums[mid]==target:
                    ans=mid
                    r=mid-1
                elif nums[mid]<target:
                    l=mid+1
                else:
                    r=mid-1
            return ans        
        def last():
            ans=-1
            l=0
            r=len(nums)-1
            while l<=r:
                mid=l+(r-l)//2
                if nums[mid]==target:
                    ans=mid
                    l=mid+1
                elif nums[mid]<target:
                    l=mid+1
                else:
                    r=mid-1 
            return ans        
        return [first(),last()]                
