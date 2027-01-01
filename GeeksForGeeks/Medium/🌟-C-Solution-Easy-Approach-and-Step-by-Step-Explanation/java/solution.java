class Solution:
    def minDecreasingSub(self, arr: list[int]) -> int:
        tails = []

        for x in arr:
            left, right = 0, len(tails)

            while left < right:
                mid = (left + right) // 2

                if tails[mid] > x:
                    right = mid
                else:
                    left = mid + 1

            if left < len(tails):
                tails[left] = x
            else:
                tails.append(x)

        return len(tails)