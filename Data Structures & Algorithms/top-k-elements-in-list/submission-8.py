import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        for num in nums:
            seen[num] += 1
        heap = []
        for num in seen:
            if len(heap) < k:
                heapq.heappush(heap, [seen[num], num])
                continue
            if len(heap) >= k and heap[0][0] < seen[num]:
                heapq.heappop(heap)
                heapq.heappush(heap, [seen[num], num])
        ret = []
        while k > 0:
            elem = heapq.heappop(heap)
            ret.append(elem[1])
            k-=1
        return ret
