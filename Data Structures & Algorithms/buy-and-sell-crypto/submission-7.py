class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        cheap = prices[0]      
        for i in range(len(prices)):
            cheap = min(prices[i], cheap)
            best = max(best, prices[i] - cheap)

        return best
        