class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st=[]
        for i in range(len(tokens)):
            if tokens[i] not in ["+", "-", "*", "/"]:
                st.append(int(tokens[i]))
            elif tokens[i]=="+":
                v1=st.pop()
                v2=st.pop()
                v=v2+v1
                st.append(v)
            elif tokens[i]=="-":
                v1=st.pop()
                v2=st.pop()
                v=v2-v1
                st.append(v)
            elif tokens[i]=="*":
                v1=st.pop()
                v2=st.pop()
                v=v2*v1
                st.append(v)
            else:
                v1=st.pop()
                v2=st.pop()
                v=int(v2/v1)
                st.append(v)
        return int(st.pop())

        