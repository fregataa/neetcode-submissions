class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        self.track(nums, 0)
        return self.res

    def track(self, nums, idx):
        if len(nums) == idx:
            self.res.append(nums[:])
            return
        for i in range(idx, len(nums)):
            nums[i], nums[idx] = nums[idx], nums[i]
            self.track(nums, idx+1)
            nums[i], nums[idx] = nums[idx], nums[i]