class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Map, s2Map = {}, {}

        if len(s1) > len(s2): return False

        for char in s1:
            s1Map[char] = 1 + s1Map.get(char,0)
        

        for i in range(len(s1)):
            s2Map[s2[i]] = 1 + s2Map.get(s2[i],0)
        
        
        l = 0

        if s1Map == s2Map: 
            return True

        for r in range(len(s1),len(s2)):
            s2Map[s2[r]] = 1 + s2Map.get(s2[r],0)
            s2Map[s2[l]] -= 1
            if s2Map[s2[l]] == 0:
                del s2Map[s2[l]]
            l+=1
            if s1Map == s2Map: return True



        return False