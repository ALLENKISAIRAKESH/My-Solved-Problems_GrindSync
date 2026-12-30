class Solution:
    def minTime(self, times: list[int]) -> int:
        n = len(times)
        times.sort()

        if n == 1:
            return times[0]
        if n == 2:
            return times[1]
        if n == 3:
            return times[0] + times[1] + times[2]

        dp = [0] * n
        dp[0] = times[0]
        dp[1] = times[1]
        dp[2] = times[0] + times[1] + times[2]

        for i in range(3, n):
            opt1 = dp[i - 1] + times[0] + times[i]
            opt2 = dp[i - 2] + times[0] + 2 * times[1] + times[i]
            dp[i] = min(opt1, opt2)

        return dp[n - 1]