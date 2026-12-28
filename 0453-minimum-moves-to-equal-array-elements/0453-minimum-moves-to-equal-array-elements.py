class Solution:
    def minMoves(self, nums: list[int]) -> int:
        num=min(nums)
        count=0
        for i in nums:
            count+=i-num 
        return count      