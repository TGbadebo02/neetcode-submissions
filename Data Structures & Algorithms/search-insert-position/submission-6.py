class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        #base case of invalid size
        if len(nums) == 0 or len(nums) > 10000:
            return 0
        
        #base case if target is the smallest or largest.
        if nums[0] > target:
            return 0

        if nums[len(nums) - 1] < target:
            return len(nums)

        #average case.
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            
            elif nums[mid] < target:
                left = mid + 1
            
            else:
                right = mid - 1

        
        return left