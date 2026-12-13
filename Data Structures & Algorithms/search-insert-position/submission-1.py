class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        #edge case handling
        # 1) base case - invalid size handling.
        # 2) edge case - either inital left/right 
        # 3) average edge case - 
        # 4) [-1 0 2 4 6 8]
       #.      0 1 2 3 4 5
        #target > mid < mid + 1

        #target < mid and mid - 1

        if len(nums) == 0 or len(nums) > 10000 : return

        if target < nums[0] :  return 0

        if target > nums[len(nums) - 1]:
            return len(nums)

        left = 0
        right = len(nums) - 1


        while left < right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid - 11
            
            elif nums[mid] < target:
                left = mid + 1
            
            elif nums[mid] > target:
                right = mid - 1


        return left + 1