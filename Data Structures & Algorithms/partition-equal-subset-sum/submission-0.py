class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        seen = set()
        seen.add(0)
        totsum = sum(nums)
        if totsum % 2 != 0:
            return False
        target = totsum // 2
        for num in nums:
            if num == target:
                return True
            for val in list(seen):
                if num + val == target:
                    return True
                elif num + val < target:
                    seen.add(num + val)
            seen.add(num)
        return False
        