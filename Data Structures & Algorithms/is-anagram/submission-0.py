class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        
        hm1 = [0]*26
        hm2 = [0]*26

        for l in s:
            hm1[ord(l)-ord('a')] +=1
        
        for l in t:
            hm2[ord(l)-ord('a')] +=1
        
        for i in range(26):
            if hm1[i] != hm2[i]:
                return False
        
        return True