class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        checked = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]

        def dfs(i,j):
            area = 1
            checked[i][j] = True
            for ni, nj in [(i-1, j), (i+1,j), (i, j-1), (i, j+1)]:
                if (
                    0 <= ni < len(grid) and 0 <= nj < len(grid[0])
                    and grid[ni][nj] == 1
                    and not checked[ni][nj]
                ):
                    area += dfs(ni,nj)
            return area

        for i, row in enumerate(grid):
            for j, g in enumerate(row):
                if g == 0 or checked[i][j]:
                    continue
                res = max(res, dfs(i,j))
        return res