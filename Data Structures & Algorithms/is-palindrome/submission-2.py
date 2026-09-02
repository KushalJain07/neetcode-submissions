import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1=re.sub(r'[^a-zA-Z0-9]','',s)
        
        s2=s1[::-1]

        # print(s1)
        # print(s2)
        if ((s1.lower())==(s2.lower())):
            return True
        else:
            return False


#my approach before larning 2 pointers and about how spaces affect palinddromes