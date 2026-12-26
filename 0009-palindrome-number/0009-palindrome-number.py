class Solution:
    def isPalindrome(self, x: int) -> bool:
        low = 0
        high = int(len(str(x))-1)
        while low<high:
            x = str(x)
            if x[low]!=x[high]:
                return False 
            low+=1
            high-=1
        return True
        