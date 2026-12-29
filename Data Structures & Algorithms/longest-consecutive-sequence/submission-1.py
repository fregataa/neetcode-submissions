class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        d = defaultdict(int)

        for n in nums:
            if d[n] == 0:
                d[n] = d[n-1] + d[n+1] + 1
                d[n-d[n-1]] = d[n]
                d[n+d[n+1]] = d[n]
            res = max(res, d[n])
        return res