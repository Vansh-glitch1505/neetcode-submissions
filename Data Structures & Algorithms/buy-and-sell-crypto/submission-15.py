class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxiProfit = 0
        minBuy = prices[0]
        for i in range(len(prices)):
            if minBuy > prices[i]:
                minBuy = prices[i]
            
            profit = prices[i] - minBuy
            maxiProfit = max(maxiProfit, profit)
        
        return maxiProfit