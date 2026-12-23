import math 

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        largest = 0
        for num in piles:
            largest = max(num, largest)
        l, r = 1, largest
        currsmallest = largest
        while l <= r:
            mid = (l + r) // 2
            totaltime = 0
            for num in piles:
                if num % mid == 0:
                    totaltime += num / mid
                else:
                    totaltime += (num // mid) + 1
            if totaltime > h:
                l = mid + 1
            else:
                currsmallest = min(currsmallest, mid)
                r = mid - 1
        return currsmallest