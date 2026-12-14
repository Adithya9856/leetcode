class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def process(a):
            st=[]
            for ch in a:
                if ch=="#":
                    if st:
                        st.pop()
                else:
                    st.append(ch)
            return st
        return process(s)==process(t)