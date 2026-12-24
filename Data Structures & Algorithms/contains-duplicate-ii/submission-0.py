class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        #1 2 3 1 
        #0 1 2 3

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j] and abs(i - j) <= k:
                    return True
        
        return False