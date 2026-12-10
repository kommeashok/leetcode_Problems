class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        for i in s:
            if i in seen:
                seen[i]+=1
            else:
                seen[i]= 1
        freq = {}
        for i in t:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        
        if seen==freq:
            return True
        else:
            return False
            
        