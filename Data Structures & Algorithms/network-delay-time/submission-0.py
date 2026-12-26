import math
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for time in times:
            fr = time[0]
            to = time[1]
            val = time[2]
            graph[fr].append([to, val])

        arr = [math.inf] * (n + 1)

        arr[k] = 0

        heap = []

        heapq.heappush(heap, [0, k])
        
        while len(heap) > 0:
            elem = heapq.heappop(heap)
            currweight = elem[0]
            node = elem[1]
            for neigh in graph[node]:
                nweight = currweight + neigh[1]
                ne = neigh[0]
                if arr[ne] > nweight:
                    arr[ne] = nweight
                    heapq.heappush(heap, [nweight, ne])
        ret = 0
        for i in range(1, n+1):
            if arr[i] == math.inf:
                return -1
            ret = max(ret, arr[i])
        return ret
        