class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        '''i=0
        for j in range(len(nums)):
            if nums[j]!=val:
                nums[i]=nums[j]
                i+=1
        return i '''
        c=0
        for i in range(len(nums)):
          if nums[i]==val:
            c+=1
        for i in range(c):
          nums.remove(val)
        return len(nums) 