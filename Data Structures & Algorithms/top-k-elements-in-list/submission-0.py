from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k<1:
            raise ValueError("k must be greater than 0")
        return [key for key, count in Counter(nums).most_common(k)]
        
        