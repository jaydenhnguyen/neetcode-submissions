class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        previous_map = {}

        for i, num in enumerate(nums):
            remaining = target - num
            if remaining in previous_map and previous_map[remaining] != i:
                return [previous_map[remaining], i]
            else:
                previous_map[num] = i

        return []
        