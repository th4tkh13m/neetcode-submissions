class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 2 pointer
        left = 0
        best_price = 0
        for i in range(len(prices)):
            price = prices[i] - prices[left]
            best_price = max(price, best_price)
            if price < 0:
                left = i
        return best_price
            


