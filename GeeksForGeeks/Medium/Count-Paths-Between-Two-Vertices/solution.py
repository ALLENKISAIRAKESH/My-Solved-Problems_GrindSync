class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        from collections import deque
        MOD = 10**9 + 7
        V = len(adj)

        indegree = [0] * V

        for i in range(V):
            for j in adj[i]:
                indegree[j] += 1

        q = deque()

        for i in range(V):
            if indegree[i] == 0:
                q.append(i)

        dp = [0] * V
        dp[u] = 1

        while q:
            node = q.popleft()

            for nei in adj[node]:
                dp[nei] = (dp[nei] + dp[node]) % MOD

                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        return dp[v]