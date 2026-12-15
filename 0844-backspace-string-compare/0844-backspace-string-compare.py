class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        sl,tl=len(s)-1,len(t)-1
        skips=skipt=0
        while sl>=0 or tl>=0:
            while sl>=0:
                if s[sl]=="#":
                    skips+=1
                    sl-=1
                elif skips>0:
                    skips-=1
                    sl-=1
                else:
                    break
            
            while tl>=0:
                if t[tl]=="#":
                    skipt+=1
                    tl-=1
                elif skipt>0:
                    skipt-=1
                    tl-=1
                else:
                    break
            
            if sl>=0 and tl>=0:
                if s[sl]!=t[tl]:
                    return False
            else:
                if sl>=0 or tl>=0:
                    return False
            sl-=1
            tl-=1
        return True