class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1

        for i in range(len(s)):
          
            if s[i].isdigit():
                
                digit = int(s[i])
                if digit>largest:
                    second = largest
                    largest = digit
                elif digit<largest and digit>second:
                    second = digit
        return second