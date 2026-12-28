class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i in range(n):
            if lights[i]>0:
                left=max(0,i-lights[i])
                right=min(n-1,i+lights[i])

                diff[left]+=1
                diff[right+1]-=1
        ans = current = 0
        for i in range(n):
            current+=diff[i]
            if current==0:
                ans+=1
                current+=1
                end = min(n, i + 3)
                diff[end] -= 1
        return ans