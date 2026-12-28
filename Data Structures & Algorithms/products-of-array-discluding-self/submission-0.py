class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        res = []
        zero_idx = set()
        for i, n in enumerate(nums):
            if n == 0:
                zero_idx.add(i)
            else:
                total *= n
        
        if len(zero_idx) >= 2:
            return [0] * len(nums)

        for i, n in enumerate(nums):
            if zero_idx:
                if i in zero_idx:
                    res.append(total)
                else:
                    res.append(0)
            else:
                res.append(int(total / n))
        
        return res