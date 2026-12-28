class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for i in range(len(s)+1):
            for j in range(i):
                if s[j:i] in words and dp[j]:
                    dp[i] = True
                    break
        return dp[len(s)]

        