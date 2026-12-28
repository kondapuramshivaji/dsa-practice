class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums=list(set(nums))
        nums.sort()
        if len(nums)>=3:
            return nums[-3]
        else:
            return max(nums)    