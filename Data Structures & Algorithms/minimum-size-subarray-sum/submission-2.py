class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        left = 0
        current_sum = 0
        min_len = float("inf")

        for right in range(len(nums)):
            # Expand the window
            current_sum += nums[right]

            # Shrink the window while the sum is valid
            while current_sum >= target:
                # Record the smallest length
                min_len = min(min_len, right - left + 1)

                # Remove the leftmost element
                current_sum -= nums[left]
                left += 1

    
        return 0 if min_len == float("inf") else min_len
