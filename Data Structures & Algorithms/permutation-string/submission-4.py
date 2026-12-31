class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        c1 = Counter(s1)
        c2 = Counter(s2[:len(s1)])
        remain = set()
        for ch1, val in c1.items():
            if c2.get(ch1, 0) >= val:
                continue
            remain.add(ch1)

        l = 0
        for r in range(len(s1), len(s2)):
            if not remain:
                return True
            
            rch = s2[r]
            c2[rch] += 1
            if c1[rch] > 0:
                if c1[rch] == c2[rch]:
                    remain.discard(rch)
                else:
                    remain.add(rch)

            lch = s2[l]
            c2[lch] -= 1
            if c1[lch] > 0:
                if c1[lch] == c2[lch]:
                    remain.discard(lch)
                else:
                    remain.add(lch)
            l += 1

        return not remain