class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        window_size = len(s1)

        s1_count = {}
        s2_count = {}

        for i in range(window_size):
            s1_count[s1[i]] = s1_count.get(s1[i], 0) + 1
            s2_count[s2[i]] = s2_count.get(s2[i], 0) + 1

        if s1_count == s2_count:
            return True

        for right in range(window_size, len(s2)):
            s2_count[s2[right]] = s2_count.get(s2[right], 0) + 1

            outside_window_char = s2[right - window_size]

            if s2_count[outside_window_char] > 1:
                s2_count[outside_window_char] -= 1
            else:
                del s2_count[outside_window_char]

            if s2_count == s1_count:
                return True

        return False
        