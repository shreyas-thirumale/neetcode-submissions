class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False
        seen = defaultdict(int)
        for ch in s1:
            seen[ch] += 1
        seen2 = defaultdict(int)
        k = len(s1)

        for i in range(k):
            seen2[s2[i]] += 1
        if seen == seen2:
            return True
        left = 0
        for i in range(k, len(s2)):
            ch = s2[left]
            left += 1
            seen2[ch] -= 1
            if seen2[ch] == 0:
                del seen2[ch]
            seen2[s2[i]] += 1
            if seen == seen2:
                return True
        return False