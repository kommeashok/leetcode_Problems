class Solution:
    def subtractProductAndSum(self, n: int) -> int:

        mul = 1
        add = 0


        for i in str(n):
            i = int(i)
            mul*=i
            add+=i
        return mul-add

        