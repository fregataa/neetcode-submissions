class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        orig = defaultdict(list)
        for i, n in enumerate(nums):
            orig[n].append(i)
        nums.sort()
        i, j = 0, len(nums) - 1
        while True:
            s = nums[i] + nums[j]
            if s < target:
                i += 1
            elif s > target:
                j -= 1
            else:
                r1 = orig[nums[i]].pop()
                r2 = orig[nums[j]].pop()
                return [r1, r2] if r1 < r2 else [r2, r1]