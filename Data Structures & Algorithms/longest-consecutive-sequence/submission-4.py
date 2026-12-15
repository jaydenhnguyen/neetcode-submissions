class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best = 0
        nums_set = set(nums)
        for num in nums_set:
            if (num - 1) not in nums_set:
                temp = num
                count = 0

                while temp in nums_set:
                    count += 1
                    temp += 1

                best = max(best, count)

        return best
        