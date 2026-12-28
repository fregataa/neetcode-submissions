class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.res = {}
        self.track([], 0, nums)
        return list(self.res.values())

    def track(self, path, i, nums):
        key = self.hash(path)
        if key not in self.res:
            self.res[key] = path[:]
        if i == len(nums):
            return
        path.append(nums[i])
        self.track(path, i+1, nums)
        path.pop()
        self.track(path, i+1, nums)
    
    def hash(self, path):
        c = Counter(path)
        v = ""
        for n in sorted(c):
            v += f"{n}:{c[n]},"
        return v