class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = []
        n = len(s)
        resLen = 0
        startIndex = -1
        for i in range(n):
            dp.append([])
            for j in range(n):
                dp[i].append(False)
        
        #[left] [right]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i <= 2 or dp[i+1][j-1]):
                    dp[i][j] = True
                    if j-i+1 > resLen:
                        resLen = j-i+1
                        startIndex = i
        
        return s[startIndex:startIndex+resLen]