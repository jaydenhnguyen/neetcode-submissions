class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        counter_t = {}

        for char in t:
            counter_t[char] = counter_t.get(char, 0) + 1

        left = 0
        counter_s = {}
        best_l = 0
        best_r = -1

        def is_counter_s_match():
            for char_temp, count in counter_t.items():
                if char_temp not in counter_s or counter_s[char_temp] < count:
                    return False
            return True

        for right in range(len(s)):
            counter_s[s[right]] = counter_s.get(s[right], 0) + 1

            while is_counter_s_match():
                if best_r == -1 or right - left < best_r - best_l:
                    best_r, best_l = right, left
                if counter_s[s[left]] > 1:
                    counter_s[s[left]] -= 1
                else:
                    del counter_s[s[left]]

                left += 1

        return s[best_l: best_r + 1]