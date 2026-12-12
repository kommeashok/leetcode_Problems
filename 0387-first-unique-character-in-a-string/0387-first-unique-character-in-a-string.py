class Solution:
    def firstUniqChar(self, s: str) -> int:

        seen = {}

        for i in range(len(s)):
            if s[i] in seen:
                seen[s[i]]+=1
            else:
                seen[s[i]]=1
        
        for key in range(len(s)):
            if seen[s[key]]==1:
                return key

        return -1