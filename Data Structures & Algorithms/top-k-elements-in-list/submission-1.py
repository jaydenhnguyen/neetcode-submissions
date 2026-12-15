class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}

        for num in nums:
            if num in count_map:
                count_map[num] += 1
            else:
                count_map[num] = 1

        res = []
        while len(res) < k:
            temp_2 = [0, 0]

            for num, count in count_map.items():
                if count > temp_2[1]:
                    temp_2 = [num, count]

            del count_map[temp_2[0]]
            res.append(temp_2[0])

        return res
        