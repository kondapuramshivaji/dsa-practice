class Solution:
    def countSubstrings(self, s: str) -> int:
        ans=0
        for i in range(len(s)):
            temp=''
            for r in range(i,len(s)):
                temp+=s[r]
                if temp==temp[::-1]:
                    ans+=1
        return ans 