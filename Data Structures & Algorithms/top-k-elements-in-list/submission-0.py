class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        res = [n[0] for n in sorted(
            c.items(), key=lambda v:-v[1]
        )][:k]
        return res