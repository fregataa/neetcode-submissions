class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        s = []

        for i, t in enumerate(temperatures):
            while s and s[-1][1] < t:
                top = s.pop()
                res[top[0]] = i - top[0]
            s.append((i, t))
        return res