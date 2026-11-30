class Solution:
    def reverseWords(self, s: str) -> str:
        res = s.split()
        result = []
        # for i in range(0,len(res)):
        #     if res[i] !="":
        #         result.append(res[i][::-1])
        #     else:
        #         continue
        # return " ".join(result)
        for i in res:
            result.append(i[::-1])
        return " ".join(result)
