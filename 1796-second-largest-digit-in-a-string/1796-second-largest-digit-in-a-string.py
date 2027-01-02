class Solution:
    def secondHighest(self, s: str) -> int:
        ans=[]
        for ch in s:
            if ch.isdigit() and int(ch) not in ans:
                ans.append(int(ch))
        ans.sort()  
        if len(ans)==0 or ans[0]==ans[-1]:
            return -1
        else:
            return ans[-2]