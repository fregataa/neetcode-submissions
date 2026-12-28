class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        def track(i, cand):
            if i == len(s):
                res.append(cand[:])
                return
            for j in range(i+1, len(s)+1):
                sub = s[i:j]
                if sub == sub[::-1]:
                    cand.append(sub)
                    track(j, cand)
                    cand.pop()
        track(0, [])
        return res