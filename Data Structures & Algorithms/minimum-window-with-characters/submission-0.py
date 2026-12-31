class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
        ctr = Counter(t)
        window = Counter()
        remain = set(t)
        res = ""
        minl = float('inf')

        l = 0
        for r, ch in enumerate(s):
            window[ch] += 1
            if ctr[ch] > 0 and ctr[ch] <= window[ch]:
                remain.discard(ch)

            if not remain:
                while l < r and (ctr[s[l]] == 0 or ctr[s[l]] < window[s[l]]):
                    window[s[l]] -= 1
                    l += 1
                cand_l = r - l + 1
                if cand_l < minl:
                    res = s[l:r+1]
                    minl = cand_l
                window[s[l]] -= 1
                remain.add(s[l])
                l += 1

        return res