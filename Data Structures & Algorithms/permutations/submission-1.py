class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        nlen = len(nums)
        result = set()

        def dfs(path, rem):
            if len(path) == len(nums):
                result.add(path[:])
                return
            if len(rem) == 0:
                return

            for idx in range(len(rem)):
                n = rem.pop(idx)
                dfs(tuple([*path, n]), rem)
                dfs(path, rem)
                rem.insert(idx, n)
        dfs(tuple(), nums[:])
        return [list(r) for r in result]