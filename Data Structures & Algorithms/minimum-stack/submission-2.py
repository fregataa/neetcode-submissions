class MinStack:

    def __init__(self):
        self.s = []
        self.mins = []
        self.minv = float('inf')

    def push(self, val: int) -> None:
        self.s.append(val)
        self.minv = min(self.minv, val)
        self.mins.append(self.minv)

    def pop(self) -> None:
        self.s.pop()
        self.mins.pop()
        if self.mins:
            self.minv = self.mins[-1]
        else:
            self.minv = float('inf')

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.mins[-1]