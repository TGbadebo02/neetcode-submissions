class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = float('inf');
        sum = 0;
        
        nums.sort()
        for i in range(len(nums)):
            sum += nums[i]
        for i in range(len(nums)):
            sum -= nums[i]
            if sum >= target:
               minLen = min((len(nums) - 1) - i + 1, minLen)
        
        return 0 if minLen == float('inf') else minLen



        