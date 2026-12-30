class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        r_nums = len(grid)
        c_nums = len(grid[0])
        checked = [[False for _ in range(c_nums)] for _ in range(r_nums)]

        def search(i,j):
            nonlocal r_nums, c_nums
            checked[i][j] = True
            for ni, nj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
                if (
                    0 <= ni < r_nums and 0 <= nj < c_nums
                    and grid[ni][nj] == "1"
                    and not checked[ni][nj]
                ):
                    search(ni, nj)

        for i, r in enumerate(grid):
            for j, g in enumerate(r):
                if g == "0":
                    continue
                if checked[i][j]:
                    continue
                search(i, j)
                res += 1
        return res