class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_num = sorted(nums)
        res = []

        for i, pivot_num in enumerate(sorted_num):
            if i > 0 and pivot_num == sorted_num[i - 1]:
                continue

            left = i + 1
            right = len(sorted_num) - 1

            while left < right:
                temp_total = sorted_num[left] + sorted_num[right]

                if temp_total < -pivot_num or (left > i + 1 and sorted_num[left - 1] == sorted_num[left]):
                    left += 1
                    continue

                if temp_total > -pivot_num:
                    right -= 1
                    continue

                if temp_total == -pivot_num:
                    res.append([pivot_num, sorted_num[left], sorted_num[right]])
                    left += 1
                    right -= 1

        return res
            