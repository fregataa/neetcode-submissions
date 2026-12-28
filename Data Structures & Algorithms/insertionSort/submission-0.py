# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        result = []

        for i in range(len(pairs)):
            p = pairs.pop(i)
            for j in range(i-1, -1, -1):
                if pairs[j].key <= p.key:
                    pairs.insert(j+1, p)
                    break
            else:
                pairs.insert(0, p)
            result.append([*pairs])
        return result