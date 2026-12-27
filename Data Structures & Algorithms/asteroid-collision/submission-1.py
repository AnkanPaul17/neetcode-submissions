class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st=[]
        for a in asteroids:
            flag=1
            while len(st)>0 and st[-1]>0 and a<0:
                if st[-1]<abs(a):
                    st.pop()
                elif st[-1]==abs(a):
                    st.pop()
                    flag=0
                    break
                else:
                    flag=0
                    break
            if flag==1:
                st.append(a)
        return st