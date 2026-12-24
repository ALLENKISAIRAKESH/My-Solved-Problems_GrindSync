class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        n = len(arr)
        q = []
        head = 0
        left = 0
        total = 0
        ans = 0

        for right in range(n):
            total += arr[right]

            while len(q) > head and arr[q[-1]] <= arr[right]:
                q.pop()

            q.append(right)

            while arr[q[head]] * (right - left + 1) - total > k:
                total -= arr[left]

                if q[head] == left:
                    head += 1

                left += 1

            ans = max(ans, right - left + 1)

        return ans