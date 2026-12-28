class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        f = [(p, s) for p, s in zip(position, speed)]
        f.sort(key=lambda x:-x[0])
        st = []

        for p, s in f:
            st.append((target - p) / s)
            if len(st) > 1 and st[-2] >= st[-1]:
                st.pop()
        return len(st)