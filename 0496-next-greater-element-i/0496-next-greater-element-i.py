class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        next={}
        for num in reversed(nums2):
            while stack and stack[-1]<=num:
                stack.pop()
            next[num]=stack[-1] if stack else -1
            stack.append(num)   
        return [next[num] for num in nums1]