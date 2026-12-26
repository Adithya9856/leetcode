class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result=[0]*101
        for bulb in bulbs:
           result[bulb] ^= 1
        ans=[]
        for i in range(len(result)):
            if result[i]==1:
                ans.append(i)
        return ans
