class Solution:
    def countGoodSubstrings(self, s: str) -> int:

        left = 0

        count = 0

        for right in range(0,len(s)):
            if right-left+1==3:
                window = s[left:right+1]
                if len(set(window))==3:
                    count+=1 
                left+=1
        return count