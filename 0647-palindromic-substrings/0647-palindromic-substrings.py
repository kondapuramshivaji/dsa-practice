class Solution:
    def countSubstrings(self, s: str) -> int:
        # ans=0
        # for i in range(len(s)):
        #     temp=''
        #     for r in range(i,len(s)):
        #         temp+=s[r]
        #         if temp==temp[::-1]:
        #             ans+=1
        # return ans 
        count=0
        for i in range(len(s)):
            l=i
            r=i
            while l>=0 and r<len(s) and s[l]==s[r]:
            
                count+=1
                l-=1
                r+=1
            l=i
            r=i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                count+=1
                l-=1
                r+=1
        return count