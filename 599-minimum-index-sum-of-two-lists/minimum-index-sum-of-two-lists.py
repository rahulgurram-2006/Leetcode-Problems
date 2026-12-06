class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        dic={}
        for i in range(len(list1)):
            dic[list1[i]]=i
        st=[]
        res=float('inf')
        for j in range(len(list2)):
            if list2[j] in dic:
                if dic[list2[j]]+j<res:
                    res=dic[list2[j]]+j
                    st=[list2[j]]
                elif dic[list2[j]]+j==res:
                    st.append(list2[j])
        return st