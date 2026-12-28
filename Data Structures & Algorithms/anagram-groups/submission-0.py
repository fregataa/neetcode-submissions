class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def hsh(s) -> str:
            c = Counter(s)
            h = ""
            for ch in sorted(c):
                h += f"{ch}:{c[ch]},"
            return h
        
        a = defaultdict(list)
        for s in strs:
            h = hsh(s)
            a[h].append(s)
        return list(a.values())