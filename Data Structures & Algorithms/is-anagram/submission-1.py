class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s)!=len(t)):
            return False

        dic1={}
        for word in s:
            if word in dic1:
                dic1[word]+=1
            else:
                dic1[word]=1
        
        dic2={}
        for word in t:
            if word in dic2:
                dic2[word]+=1
            else:
                dic2[word]=1

        if dic1==dic2:
            return True
        else:
            return False
            
#my own approach whihc beats 51% 