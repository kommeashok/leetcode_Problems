class Solution:
    def secondHighest(self, s: str) -> int:
        # largest = -1
        # second = -1

        # for i in range(len(s)):
          
        #     if s[i].isdigit():
                
        #         digit = int(s[i])
        #         if digit>largest:
        #             second = largest
        #             largest = digit
        #         elif digit<largest and digit>second:
        #             second = digit
        # return second

        seen = {}
        for i in s:
            if i.isdigit():
                digit = int(i)
                seen[digit] = digit
        digits = sorted(seen.keys())

        if len(digits)<2:
            return -1
        return digits[-2]