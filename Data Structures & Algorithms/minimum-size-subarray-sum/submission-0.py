class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = float('inf');

        for i in range(len(nums)):
            currentSum = 0
            for j in range(i,len(nums)):
                currentSum += nums[j]

                if currentSum >= target:
                     minLen = min(minLen, j - i + 1)
        

        return 0 if minLen == float('inf') else minLen