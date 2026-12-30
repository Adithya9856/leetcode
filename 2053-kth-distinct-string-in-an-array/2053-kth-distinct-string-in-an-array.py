class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for char in arr:
            freq[char]=freq.get(char,0)+1
        li=[]
        for word in freq:
            if freq[word]==1:
                li.append(word)
        if len(li)<k:
            return ""
        return li[k-1]