class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        diff = 0

        for i in range(1, len(prices)):
            p = prices[i]
            print(p)
            lowest = min(p, lowest)
            print(lowest)
            diff = max(diff, p - lowest)
            print(diff)
        
        return diff