class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        d={}
        for i,num in enumerate(numbers):
            diff=target-num
            if diff in d:
                return [d[diff],i+1]  
            d[num]=i+1       