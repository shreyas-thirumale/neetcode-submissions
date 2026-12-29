class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        longest = 0
        for i in range(len(s)):
            ch = s[i]
            while ch in seen:
                seen.discard(s[left])
                left += 1
            seen.add(ch)
            longest = max(longest, i - left + 1)

        return longest


        