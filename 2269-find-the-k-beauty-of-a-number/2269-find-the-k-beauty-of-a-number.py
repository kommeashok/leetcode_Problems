class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
       

        count = 0
        res = str(num)
        for i in range(0,len(res)-k+1):
            result = res[i:i+k]
            div = int(result)
            if div!=0 and num%div ==0:
                count+=1
        return count 