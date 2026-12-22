import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for num in nums:
            if num in seen:
                seen[num] = seen[num] + 1
            else:
                seen[num] = 1
        arr = []
        for elem in seen:
            heapq.heappush(arr, [-seen[elem], elem])
        ret = []
        while k > 0:
            elem = heapq.heappop(arr)
            ret.append(elem[1])
            k-=1
        return ret
