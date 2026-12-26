class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        l = 0
        while l < len(prices):
            r = l + 1
            while r < len(prices):
                profit = prices[r] - prices[l]
                print(l, r, profit)
                maxProfit = max(maxProfit, profit)
                r += 1
            l += 1
        return maxProfit

        