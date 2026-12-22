class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # ans = 0
        # left = 0
        # count_char = [0] * 26
        # for right in range(len(s)):
        #     count_char[ord(s[right]) - ord("A")] += 1
        #     while right - left + 1 - max(count_char) > k:
        #         count_char[ord(s[left]) - ord("A")] -= 1
        #         left += 1

        #     ans = max(ans, right - left + 1)
        # return ans

        left = 0
        ans = 0
        seen = {}
        max_freq_in_window = 0

        for right in range(len(s)):
            seen[s[right]] = seen.get(s[right], 0) + 1
            len_of_window = right - left + 1

            max_freq_in_window = max(max_freq_in_window, seen[s[right]])
            while len_of_window - max_freq_in_window > k:
                seen[s[left]] -= 1
                left += 1
                len_of_window = right - left + 1

            ans = max(ans, len_of_window)

        return ans
        