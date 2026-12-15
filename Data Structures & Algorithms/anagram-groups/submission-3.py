class Solution:
    def get_alphabet_index(self, char: str) -> int:
        return ord(char) - ord("a")

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res_map = {}

        for s in strs:
            alphabet_count = [0] * 26
            for c in s:
                alphabet_count[self.get_alphabet_index(c)] += 1

            count_as_key = tuple(alphabet_count)
            if count_as_key in res_map:
                res_map[count_as_key].append(s)
            else:
                res_map[count_as_key] = [s]

        return [val for val in res_map.values()]
        