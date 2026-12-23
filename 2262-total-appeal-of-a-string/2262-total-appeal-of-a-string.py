class Solution:
    def appealSum(self, s: str) -> int:
        occur={}
        total=0
        current=0
        for i in range(len(s)):
            ch=s[i]
            if ch in occur:
                prev=occur[ch]
            else:
                prev=-1
            contribution=i-prev
            current=current+contribution
            total+=current
            occur[ch]=i
        return total