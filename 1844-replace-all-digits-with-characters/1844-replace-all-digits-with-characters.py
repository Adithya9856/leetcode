class Solution:
    def replaceDigits(self, s: str) -> str:
        result=""
        for i in range(len(s)):
            if "a"<=s[i]<="z":
                result+=s[i]
            elif s[i].isdigit():
                value=int(s[i])
                char=chr((ord(s[i-1])+value))
                result+=char
        return result
