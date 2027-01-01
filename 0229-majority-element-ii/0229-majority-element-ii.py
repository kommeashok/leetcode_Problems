class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        length = n//3
        seen = {}
        store = []
        for i in range(len(nums)):
            if nums[i] in seen:
                seen[nums[i]]+=1
            else:
                seen[nums[i]]=1
        
        for key,value in seen.items():
            if value>length:
                store.append(key)
        return store
        
        