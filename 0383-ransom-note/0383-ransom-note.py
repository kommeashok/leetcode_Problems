class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = {}
        for i in range(len(magazine)):
            if magazine[i] in freq:
                freq[magazine[i]]+=1
            else:
                freq[magazine[i]]=1

        for j in range(0,len(ransomNote)):
            if ransomNote[j] in freq:
                if freq[ransomNote[j]]==0:
                    return False
                freq[ransomNote[j]]-=1
            else:
                return False
        return True

       

        # for i in range(len(magazine)):
        #     for j in range(0,len(ransomNote)-len(magazine)+1):
        #         if magazine[i]!=ransomNote:
        #             return False
        # return True

        

