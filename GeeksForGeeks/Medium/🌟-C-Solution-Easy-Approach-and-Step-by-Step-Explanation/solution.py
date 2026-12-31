class Solution:
    def rotation(self, n: int) -> list[int]:
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] = i & -i

        def add(i: int, delta: int) -> None:
            while i <= n:
                bit[i] += delta
                i += i & -i

        def find_kth(k: int) -> int:
            idx = 0
            step = 1 << (n.bit_length() - 1)
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < k:
                    k -= bit[nxt]
                    idx = nxt
                step >>= 1
            return idx + 1 

        ans = [0] * n
        remaining = n
        cur_rank = 0  
        for k in range(1, n + 1):
            cur_rank = (cur_rank + k) % remaining
            pos = find_kth(cur_rank + 1)
            ans[pos - 1] = k
            add(pos, -1)
            remaining -= 1

        return ans