class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        def track(i, l):
            if i == len(nums):
                result.append(l[:])
                return
            track(i+1, [*l, nums[i]])
            track(i+1, l)
        
        track(0, [])
        return result