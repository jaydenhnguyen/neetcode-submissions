class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # ans = 0
        # left, right = 0, 0
        # seen = dict()

        # for right, char in enumerate(s):
        #     if char in seen and left <= seen[char]:
        #         left = seen[char] + 1
        #     seen[char] = right
        #     ans = max(ans, right - left + 1)
        # return ans

        left = 0
        ans = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            ans = max(ans, right - left + 1)
            
        return ans