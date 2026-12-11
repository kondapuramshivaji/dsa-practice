class Solution:
    def isPalindrome(self, s: str) -> bool:
        s="".join(ch.lower() for ch in s if ch.isalnum())
        """def check(left,right):
            if left >= right:
                return True
            if s[left] != s[right]:
                return False
            return check(left+1,right-1)        
        return    check(0,len(s)-1)"""    
        l=0
        r=len(s)-1
        for i in range(len(s)):
          if s[l]!=s[r]:
            return False
            break
          else:
            l+=1
            r-=1
        if l>r:
          return True