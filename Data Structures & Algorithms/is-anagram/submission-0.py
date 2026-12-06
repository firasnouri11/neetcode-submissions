class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t) : return False 
        else:
            themap_s = {}  
            themap_t = {}  

            #s= jarrad   t=rajrad
            #themap= (("j",1), ("r",2), ("a",2))
            for i in range (0, len(s)) :
                themap_s[s[i]] = themap_s.get(s[i],0) +1
                themap_t[t[i]] = themap_t.get(t[i],0) +1

            return themap_s == themap_t

