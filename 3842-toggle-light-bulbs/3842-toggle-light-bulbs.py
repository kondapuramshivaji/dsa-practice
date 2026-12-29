class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        bulbs.sort()
        for i in bulbs:
            if i in ans:
                ans.remove(i)
            else:
                ans.append(i)    
        return ans                    