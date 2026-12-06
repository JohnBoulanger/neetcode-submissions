class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        # empty string case
        dp[0] = 1

        for i in range(1, len(s) + 1):
            # can use s[i] as its own entry
            if s[i-1] != "0":
                dp[i] += dp[i-1]

            # can pair s[i] with previous digit
            if i >= 2 and (s[i-2] == "1" or s[i-2] == "2" and int(s[i-1]) <= 6):
                dp[i] += dp[i-2]

        return dp[len(s)] 