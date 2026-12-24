class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        # max=nums[0]
        # for i in range(len(nums)):
        #     if nums[i]>max:
        #         max=nums[i]
        # return nums.index(max) 
        l=0
        r=len(nums)-1
        while l<r:
            mid=l+(r-l)//2
            if nums[mid]>nums[mid+1]:
                r=mid
            else:
                l=mid+1

        return l            