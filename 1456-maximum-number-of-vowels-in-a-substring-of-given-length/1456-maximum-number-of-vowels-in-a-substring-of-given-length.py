class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        left = 0
        maximum = float('-inf')
        count = 0
        for i in range(0,len(s)):
            
            if s[i] in 'aeiou':
                count+=1

            if i-left+1==k:
               
                maximum = max(maximum,count)
               
                if s[left] in 'aeiou':
                    count-=1
                left+=1
               
        return maximum
                