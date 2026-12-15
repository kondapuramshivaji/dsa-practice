class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        actual_sum=0
        sum_nums=sum(nums)
        for i in range(1,len(nums)+1):
            actual_sum+=i
        return actual_sum-sum_nums   
