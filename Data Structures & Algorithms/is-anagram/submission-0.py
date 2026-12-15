class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_seen = {}

        if len(s) != len(t):
            return False

        for char in s:
            if char in s_seen:
                s_seen[char] += 1
            else:
                s_seen[char] = 1

        for char in t:
            if char not in s_seen:
                return False
            elif s_seen[char] > 1:
                s_seen[char] -= 1
            else:
                del s_seen[char]

        return s_seen == {}

        