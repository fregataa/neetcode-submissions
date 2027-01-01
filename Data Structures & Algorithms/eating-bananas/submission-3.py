class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)+1
        res = float('inf')

        while l<r:
            mid = (l+r)//2
            cand = self.eat(piles, mid)
            if cand > h:
                l = mid + 1
            else:
                res = min(res, mid)
                r = mid
        return res

    def eat(self, piles, k) -> int:
        res = 0
        for p in piles:
            res += p // k
            if p % k > 0:
                res += 1
        return res