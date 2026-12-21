class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        left = 0
        count_char = [0] * 26
        for right in range(len(s)):
            count_char[ord(s[right]) - ord("A")] += 1
            while right - left + 1 - max(count_char) > k:
                count_char[ord(s[left]) - ord("A")] -= 1
                left += 1

            ans = max(ans, right - left + 1)
        return ans
        