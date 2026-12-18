class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:

        # seen = {}

        # for i in range(len(nums)):
        #     if nums[i] in seen:
        #         seen[nums[i]]+=1
        #     else:
        #         seen[nums[i]]=1
        # for i in seen:
        #     if seen[i]==1:
        #         return i      


        low = 0
        high = len(nums)-1
        while low<high:
            mid = low + (high-low)//2

            if mid%2==1:
                mid = mid-1
            if nums[mid]==nums[mid+1]:
                low = mid+2
            else:
                high = mid 
        return nums[low]