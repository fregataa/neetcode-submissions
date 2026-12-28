class Solution:
    def isValid(self, s: str) -> bool:
        l = []
        for ch in s:
            if ch in ("[", "(", "{"):
                l.append(ch)
                continue
            if not l:
                return False
            top = l.pop()
            if ch == "]":
                if top != "[":
                    return False
            elif ch == ")":
                if top != "(":
                    return False
            elif ch == "}":
                if top != "{":
                    return False

        return not l