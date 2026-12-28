class Solution:
    def longestPalindrome(self, s: str) -> str:
        # res=""
        # for i in range(len(s)):
        #     temp=''
        #     for r in range(i,len(s)):
        #         temp+=s[r]
        #         if temp==temp[::-1] and len(temp) > len(res):
        #             res=temp
        # return res
        res=""
        for i in range(len(s)):
            l=i
            r=i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1 > len(res):
                    res=s[l:r+1]
                l-=1
                r+=1
            l=i
            r=i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1 > len(res):
                    res=s[l:r+1]
                l-=1
                r+=1
        return res                 