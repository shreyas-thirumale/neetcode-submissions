import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        largest = 0
        for num in nums:
            seen[num] += 1
            largest = max(largest, seen[num])
        bucket = [[] for _ in range(largest + 1)]
        for key in seen:
            bucket[seen[key]].append(key)
        ret = []
        i = len(bucket) - 1
        while k > 0:
            for num in bucket[i]:
                if k > 0:
                    ret.append(num)
                    k-=1
            i-=1
        return ret
                    
                
