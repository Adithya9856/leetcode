class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        n=len(temp)
        stack=[]
        ans=[0]*n
        for i in range(n-1,-1,-1):
            while stack and temp[stack[-1]]<=temp[i]:
                stack.pop()
            if stack:
                ans[i]=stack[-1]-i
            stack.append(i)
        return ans