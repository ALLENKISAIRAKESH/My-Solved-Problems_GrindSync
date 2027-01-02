class Solution:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        def f(k: int) -> int:
            res = c = 0
            for x in arr:
                c = c + 1 if x <= k else 0
                res += c
            return res

        return f(r) - f(l - 1)