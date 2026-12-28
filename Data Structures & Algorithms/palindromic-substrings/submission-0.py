class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        dp = [[False] * len(s) for _ in range(len(s))]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                word = s[i:j+1]
                if len(word) == 1:
                    dp[i][j] = True
                    count += 1
                elif len(word) == 2:
                    if s[i] == s[j]:
                        dp[i][j] = True
                        count+=1
                else:
                    if s[i] == s[j] and dp[i+1][j-1] == True:
                        dp[i][j] = True
                        count += 1
        return count
        