class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        d = r - l

        if n > 2 * d + 1:
            return [-1]

        p = max(1, n - 1 - d)

        ans = list(range(r - p, r + 1))
        ans += list(range(r - 1, r - (n - p), -1))

        return ans