class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
            
        left = 1
        window_size = len(s1)

        s1_count = {}
        s2_count = {}

        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        for i in range(window_size):
            s2_count[s2[i]] = s2_count.get(s2[i], 0) + 1
        
        if s1_count == s2_count:
            return True

        for right in range(window_size, len(s2)):
            s2_count[s2[right]] = s2_count.get(s2[right], 0) + 1

            if s2_count[s2[left - 1]] > 1:
                s2_count[s2[left -1]] -= 1
            else:
                del s2_count[s2[left - 1]]

            if s2_count == s1_count:
                return True

            left += 1

        return False

        