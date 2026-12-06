class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        from collections import deque

        n = len(adj)
        indegree = [0] * n
        ancestors = [set() for _ in range(n)]

        for u in range(n):
            for v in adj[u]:
                indegree[v] += 1

        q = deque(i for i in range(n) if indegree[i] == 0)

        while q:
            u = q.popleft()

            for v in adj[u]:
                ancestors[v].add(u)
                ancestors[v].update(ancestors[u])

                indegree[v] -= 1

                if indegree[v] == 0:
                    q.append(v)

        return [sorted(a) for a in ancestors]