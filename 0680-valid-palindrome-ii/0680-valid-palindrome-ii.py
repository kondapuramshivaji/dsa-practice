class Solution:
    def validPalindrome(self, s: str) -> bool:
        def checking_bro(l,r):
            while l < r:
                if s[l]!=s[r]:
                    return False
                l+=1
                r-=1
            return True   

        l=0
        r=len(s)-1
        while l<r:
            if s[l]==s[r]:
                l+=1
                r-=1
            else:    
                return (checking_bro(l+1,r) or checking_bro(l,r-1))
        return True    