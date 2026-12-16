class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=[]
        for i in range(len(nums1)):
            g=-1
            for j in range(nums2.index(nums1[i]),len(nums2)):
                if nums2[j] > nums1[i]:
                    g=nums2[j]
                    break
            res.append(g)
        return res            