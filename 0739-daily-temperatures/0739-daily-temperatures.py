class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        n=len(temp)
        stack=[]
        ans=[0]*n
        for i in range(n):
            while stack and temp[stack[-1]]<temp[i]:
               prev = stack.pop()
               ans[prev]=i-prev
            stack.append(i)
        return ans