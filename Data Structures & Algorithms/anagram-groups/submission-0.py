from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)

        for word in strs:
            counter = Counter(word)
            counter_tuple = frozenset(counter.items())
            grouped[counter_tuple].append(word)

        return list(grouped.values())