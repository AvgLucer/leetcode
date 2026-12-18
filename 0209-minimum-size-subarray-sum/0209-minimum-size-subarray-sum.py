class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        total = 0
        min_len = float("inf")

        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                min_len = min(right - left + 1  , min_len)

                total -= nums[left]
                left +=1 
        
        return 0 if min_len == float("inf") else min_len
        