class MinStack:

    def __init__(self):
        self.s = []
        self.mins = []

    def push(self, val: int) -> None:
        self.s.append(val)
        minv = min(self.mins[-1], val) if self.mins else val
        self.mins.append(minv)

    def pop(self) -> None:
        self.s.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.mins[-1]