class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        mod = 10**9 + 7
        k = len(arr)
        seq = [x % mod for x in arr]

        product = 1
        for x in seq:
            product = (product * x) % mod

        zeros = 0

        for i in range(k, n + 1):
            val = product if zeros == 0 else 0
            old = seq[i - k]

            seq.append(val)

            if old == 0:
                zeros -= 1
            else:
                product = (product * pow(old, mod - 2, mod)) % mod

            if val == 0:
                zeros += 1
            else:
                product = (product * val) % mod

        return seq[n]