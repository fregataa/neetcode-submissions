nums = {
    "2": ["a","b","c",],
    "3": ["d","e","f",],
    "4": ["g","h","i",],
    "5": ["j","k","l",],
    "6": ["m","n","o",],
    "7": ["p","q","r","s",],
    "8": ["t","u","v",],
    "9": ["w","x","y","z",],
}

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        res = []

        def track(cand):
            if len(cand) == len(digits):
                res.append(cand)
                return
            
            next_num = digits[len(cand)]
            for ch in nums[next_num]:
                track(cand + ch)
        track("")
        return res