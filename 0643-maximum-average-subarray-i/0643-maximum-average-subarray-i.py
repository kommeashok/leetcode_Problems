class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left = 0
        # window_sum = sum(nums[:k])
        window_sum = 0
        maximum = float('-inf')
        # maximum = window_sum
        for i in range(len(nums)):
        # for i in range(k,len(nums)):
            # window_sum+=nums[i] - nums[i-k]
            window_sum+=nums[i]
            if i-left+1==k:
                maximum = max(maximum,window_sum)
                window_sum-=nums[left]
                left+=1
            # if i-left+1==k:
            #     maximum = max(maximum,window_sum)
                # window_sum-=nums[left]
                # left+=1
            

        return maximum/k


        




