class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 1 2 3 1
        # 0 1 2 3
        # left pointer
        # right pointer
        windowSet = set()

        for i in range(len(nums)):
            if i > k:
                windowSet.remove(nums[i - k - 1])

            if nums[i] in windowSet:
                return True

            windowSet.add(nums[i])

        return False
