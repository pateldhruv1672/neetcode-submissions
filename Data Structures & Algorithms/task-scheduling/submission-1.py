from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        max_frq = max(freq.values())
        max_count = sum(1 for v in freq.values() if v == max_frq)

        allot = (max_frq - 1) * (n + 1) + max_count
        return max(allot, len(tasks))