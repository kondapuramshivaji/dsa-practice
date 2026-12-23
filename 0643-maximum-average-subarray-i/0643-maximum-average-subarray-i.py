class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l = 0
        temp = 0
        ans = float('-inf')
        for r in range(len(nums)):
            temp += nums[r]
            if r - l + 1 > k:
                temp -= nums[l]
                l += 1
            if r - l + 1 == k:
                avg = temp / k
                ans = max(ans, avg)
        return ans 