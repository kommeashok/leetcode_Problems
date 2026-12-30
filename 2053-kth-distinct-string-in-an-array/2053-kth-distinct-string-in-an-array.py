class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        seen = {}
        count = 0
        for i in range(len(arr)):
            if arr[i] in seen:
                seen[arr[i]]+=1
            else:
                seen[arr[i]]=1
        
        for i,v in seen.items():
            if v==1:
                count+=1
                if count==k:
                    return i 
        return ""