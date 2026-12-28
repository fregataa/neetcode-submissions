import json

class Solution:

    def encode(self, strs: List[str]) -> str:
        d = {
            i: s for i, s in enumerate(strs)
        }
        return json.dumps(d)

    def decode(self, s: str) -> List[str]:
        res = []
        d = json.loads(s)
        for i in sorted(d.keys(), key=lambda x:int(x)):
            s = d[i]
            res.append(s)
        return res