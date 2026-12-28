class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        minn = float("inf")

        for p in prices:
            result = max(result, p - minn)
            if p < minn:
                minn = p
        return result