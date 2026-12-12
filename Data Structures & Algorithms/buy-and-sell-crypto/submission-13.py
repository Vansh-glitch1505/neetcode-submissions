class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        maxiProfit = 0
        minPrice = prices[0]

        for i in range(len(prices)):
            if minPrice > prices[i]:
                minPrice = prices[i]
            
            profit = prices[i] - minPrice
            maxiProfit = max(profit, maxiProfit)
        
        return maxiProfit