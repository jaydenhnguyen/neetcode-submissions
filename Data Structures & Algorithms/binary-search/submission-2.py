class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # temp_nums = nums.copy()
        # middle_ind = (len(temp_nums) // 2)

        # while len(temp_nums) > 1:
        #     if target < temp_nums[middle_ind]:
        #         temp_nums = temp_nums[0:middle_ind]
        #     else:
        #         temp_nums = temp_nums[middle_ind:]

        #     middle_ind = len(temp_nums) // 2

        # if temp_nums[0] == target:
        #     return nums.index(target)
        # else:
        #     return -1
        left = 0
        right = len(nums) - 1

        while left <= right:
            median = (left + right) // 2
            if target > nums[median]:
                left = median + 1
            elif target < nums[median]:
                right = median - 1
            elif nums[median] == target:
                return median

        return -1


        