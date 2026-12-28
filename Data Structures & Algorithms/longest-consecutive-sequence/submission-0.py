class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        cnt = defaultdict(int)

        for n in nums:
            if cnt[n] > 0:
                continue
            cnt[n] = cnt[n-1] + cnt[n+1] + 1
            cnt[n - cnt[n-1]] = cnt[n]
            cnt[n + cnt[n+1]] = cnt[n]
            res = max(res, cnt[n])
        return res