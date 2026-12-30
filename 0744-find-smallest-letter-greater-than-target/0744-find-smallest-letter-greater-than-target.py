class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        # res=""
        # for i in range(len(letters)):
        #     if ord(letters[i])>ord(target):
        #         res=letters[i]
        #         break
        #     else:
        #         return letters[0]    
        # return res 
        l=0
        r=len(letters)-1
        while l<=r:
            mid=l+(r-l)//2
            if target >= letters[mid]:
                l=mid+1
            else:
                r=mid-1
        if l==len(letters) or r<0:
            return letters[0]
        else:
            return letters[l]                  
        