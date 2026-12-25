class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        counter_t = {}

        for char in t:
            counter_t[char] = counter_t.get(char, 0) + 1

        have = 0
        need = len(counter_t)
        left = 0
        counter_s = {}
        best_l = 0
        best_r = -1

        for right in range(len(s)):
            if s[right] in t:
                counter_s[s[right]] = counter_s.get(s[right], 0) + 1
                if counter_s[s[right]] == counter_t[s[right]]:
                    have += 1

            while have == need:
                if best_r == -1 or right - left < best_r - best_l:
                    best_r, best_l = right, left

                if s[left] in t:
                    counter_s[s[left]] -= 1

                    if counter_s[s[left]] < counter_t[s[left]]:
                        have -= 1

                left += 1

        return s[best_l: best_r + 1]