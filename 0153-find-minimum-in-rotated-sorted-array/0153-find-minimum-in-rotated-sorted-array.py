class Solution:
    def findMin(self, nums: list[int]) -> int:

        minimum = float('inf')
        low = 0
        high = len(nums)-1

        while low<=high:
            mid = low + (high-low)//2

            if nums[low]<=nums[mid]:
                # lowest = nums[low]
                minimum = min(nums[low],minimum)
                low = mid+1
            else:
                if nums[mid]<=nums[high]:
                    # lowest = nums[mid+1]
                    minimum = min(nums[mid],minimum)
                    high = mid-1
        return minimum


        

        