class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def track(i, palins, cand):
            if i == len(s):
                if cand:
                    if cand == cand[::-1]:
                        res.append(palins + [cand])
                else:
                    res.append(palins[:])
                return

            track(i+1, palins, cand+s[i])
            if cand and cand == cand[::-1]:
                palins.append(cand)
                track(i+1, palins, s[i])
                palins.pop()
        track(0, [], "")
        return res