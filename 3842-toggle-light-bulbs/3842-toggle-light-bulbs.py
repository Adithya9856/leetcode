class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        result=[]
        for bulb in bulbs:
            if bulb in result:
                result.remove(bulb)
            else:
                result.append(bulb)
        return result
