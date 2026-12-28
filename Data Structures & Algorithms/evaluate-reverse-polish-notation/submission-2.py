class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        l = []

        for t in tokens:
            if t == "+":
                op1 = l.pop()
                op2 = l.pop()
                l.append(op2+op1)
            elif t == "-":
                op1 = l.pop()
                op2 = l.pop()
                l.append(op2-op1)
            elif t == "*":
                op1 = l.pop()
                op2 = l.pop()
                l.append(op2*op1)
            elif t == "/":
                op1 = l.pop()
                op2 = l.pop()
                l.append(int(op2/op1))
            else:
                l.append(int(t))
        return l[-1]