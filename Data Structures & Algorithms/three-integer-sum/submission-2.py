class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_num = sorted(nums)
        res = []
        seen = set()
        already_had = set()

        for i, pivot_num in enumerate(sorted_num):
            if pivot_num in seen:
                continue

            seen.add(pivot_num)
            left = i + 1
            right = len(sorted_num) - 1

            while left < right:

                temp_total = sorted_num[left] + sorted_num[right]

                if temp_total == -pivot_num:
                    if (pivot_num, sorted_num[left], sorted_num[right]) not in already_had:
                        res.append([pivot_num, sorted_num[left], sorted_num[right]])
                    already_had.add((pivot_num, sorted_num[left], sorted_num[right]))
                    left += 1
                    right -= 1

                if temp_total < -pivot_num:
                    left += 1
                    continue

                if temp_total > -pivot_num:
                    right -= 1
                    continue

        return res
            