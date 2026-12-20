class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        ans = 0
        
        for price in prices:
            ans = max(ans, price - min_price)
            if price < min_price:
                min_price = price
                
        return ans
        