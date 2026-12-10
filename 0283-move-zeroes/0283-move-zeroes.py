class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        write = 0

        for right in range(len(nums)):
            if nums[right]!=0:
                nums[write],nums[right] = nums[right],nums[write]
                write+=1


