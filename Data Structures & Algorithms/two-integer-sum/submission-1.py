class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}

        for i, num in enumerate(nums):
            if num in nums_dict:
                nums_dict[num].append(i)
            else:
                nums_dict[num] = [i]

        for num, indexes in nums_dict.items():
            remaining = target - num
            if remaining in nums_dict:
                if remaining == num:
                    if len(nums_dict[num])> 1:
                        return nums_dict[num]
                    else:
                        continue
                return [indexes[0], nums_dict[remaining][0]]
        
        return []
        