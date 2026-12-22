class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq=[0]*26
        for ch in s:
            freq[ord(ch)-ord('a')]+=1   
        counts=[]
        for count in freq:
            if count>0:
                counts.append(count)
        if len(counts)<=k:
            return 0
        counts.sort()
        total=0
        for count in range(len(counts)-k):
            total+=counts[count]
        return total

        # freq={}
        # for ch in s:
        #     freq[ch]=freq.get(ch,0)+1
        
        # if len(freq)<=k:
        #     return 0
        # counts=[]
        # for ch in freq:
        #     counts.append(freq[ch])
        # counts.sort()
        # total=0
        # for i in range(len(freq)-k):
        #     total+=counts[i]
        # return total
