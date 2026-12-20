class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        left = 0
        right = left + 1

        while left < right < len(prices):
            if prices[right] < prices[left]:
                left = right
                right += 1
            else:
                ans = max(ans, prices[right] - prices[left])
                right += 1
        return ans
        