class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = defaultdict(int)
        for ch in s:
            map1[ch] += 1
        map2 = defaultdict(int)
        for ch in t:
            map2[ch] += 1
        return map1 == map2