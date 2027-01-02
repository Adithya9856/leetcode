class Solution:
    def secondHighest(self, s: str) -> int:
        largest=-1
        s_largest=-1
        for ch in s:
            if "0" <= ch <= "9":
                ch=int(ch)
                if ch > largest:
                    s_largest=largest
                    largest=ch
                elif ch > s_largest and ch != largest:
                    s_largest=ch
        return s_largest