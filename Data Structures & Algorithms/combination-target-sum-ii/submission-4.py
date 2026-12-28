class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def track(i, l, s):
            if s == target:
                result.append(l[:])
                return
            
            for idx in range(i, len(candidates)):
                if idx > i and candidates[idx] == candidates[idx-1]:
                    continue
                n = candidates[idx]
                if s+n > target:
                    break
                l.append(n)
                track(idx+1, l, s+n)
                l.pop()
        
        track(0, [], 0)
        return result