class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res_map = defaultdict(list)

        for s in strs:
            alphabet_count = [0] * 26
            for c in s:
                alphabet_count[ord(c) - ord("a")] += 1
            
            res_map[tuple(alphabet_count)].append(s)

        return list(res_map.values())
        