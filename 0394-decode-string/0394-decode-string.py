class Solution:
    def decodeString(self, s: str) -> str:
        st=[]
        num=0
        curr=""
        for ch in s:
            if ch.isdigit():
                num=num*10+int(ch)
            elif ch=='[':
                st.append((curr,num))
                num=0
                curr=""
            elif ch==']':
                prev_str,repeat=st.pop()
                curr=prev_str+curr*repeat
            else:
                curr+=ch
        return curr