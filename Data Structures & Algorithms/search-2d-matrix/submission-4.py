class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        l, r = 0, m*n
        while l<r:
            mid = (l+r) // 2
            mid_v = matrix[mid//n][mid%n]
            if mid_v == target:
                return True
            elif mid_v < target:
                l = mid + 1
            else:
                r = mid
        return False