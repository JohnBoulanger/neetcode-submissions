class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s))
        # base case of only 1 char
        dp[0] = 0 if s[0] == "0" else 1

        for i in range(1, len(s)):
            # can pair current digit with last one
            if (s[i-1] == "1" and s[i] != "0") or (s[i-1] == "2" and s[i] > "0" and s[i] < "7"):
                if i == 1:
                    dp[i] = dp[i-1] + 1
                else:
                    dp[i] = dp[i-1] + dp[i-2]
            elif s[i] == "0":
                if s[i-1] == "1" or s[i-1] == "2":
                    if i == 1:
                        dp[i] = 1
                    else:    
                        dp[i] = dp[i-2]
                else:
                    dp[i] = 0
            else:
                dp[i] = dp[i-1]

        return dp[len(s) - 1]