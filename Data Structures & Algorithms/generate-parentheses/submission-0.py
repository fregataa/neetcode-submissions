class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def track(i, open_cnt, path):
            if i == n*2:
                if open_cnt > 0:
                    return
                res.append("".join(path))
                return
            
            path.append("(")
            track(i+1, open_cnt+1, path)
            path.pop()
            if open_cnt > 0:
                path.append(")")
                track(i+1, open_cnt-1, path)
                path.pop()

        track(0, 0, [])
        return res