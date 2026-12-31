class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        maxf = 0
        d = {}
        start = 0

        for i, ch in enumerate(s):
            d[ch] = d.get(ch, 0) + 1
            maxf = max(maxf, d[ch])

            while (i - start + 1) - maxf > k:
                d[s[start]] -= 1
                start += 1
            res = max(res, i - start + 1)
        return res
