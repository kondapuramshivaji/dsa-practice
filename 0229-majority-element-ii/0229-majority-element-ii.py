class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dici={}
        arr=[]
        d={}
        for i in range(len(nums)):
            d[nums[i]]=d.get(nums[i],0)+1
        for i in d.keys():
            if d[i]>len(nums)//3:
                arr.append(i)
        return arr              