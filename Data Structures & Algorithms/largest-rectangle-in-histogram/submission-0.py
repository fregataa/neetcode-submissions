class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        st = []

        for i, h in enumerate(heights):
            start = i
            while st and st[-1][1] > h:
                si, sh = st.pop()
                res = max(res, sh * (i-si))
                start = si
            st.append((start, h))
        
        for i, h in st:
            res = max(res, h*(len(heights)-i))
        return res