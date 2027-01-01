class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        full = []
        for r in matrix:
            full.extend(r)
        l, r = 0, len(full)

        while l<r:
            mid = (l+r) // 2
            mid_v = full[mid]

            if mid_v == target:
                return True
            elif mid_v < target:
                l = mid + 1
            else:
                r = mid
        return False