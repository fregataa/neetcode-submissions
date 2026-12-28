class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        
        def track(i, t, s):
            if s == target:
                result.append(t)
                return
            elif s > target:
                return
            for idx in range(i, len(nums)):
                n = nums[idx]
                track(idx, [*t, n], s+n)
        
        track(0, [], 0)
        return result

        # result = set()
        
        # def track(i, t, s):
        #     if s == target:
        #         result.add(t)
        #         return
        #     elif s > target:
        #         return
        #     for idx in range(i, len(nums)):
        #         n = nums[idx]
        #         track(idx, tuple([*t, n]), s+n)
        
        # track(0, tuple(), 0)
        # return [list(r) for r in result]