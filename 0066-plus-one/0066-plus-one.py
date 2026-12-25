class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        ans=''
        ans1=[]
        for i in range(len(digits)):
            ans+=str(digits[i])
        ans=int(ans)
        ans=ans+1
        ans=str(ans)
        for i in range(len(ans)):
            ans1.append(int(ans[i]))
        return ans1 