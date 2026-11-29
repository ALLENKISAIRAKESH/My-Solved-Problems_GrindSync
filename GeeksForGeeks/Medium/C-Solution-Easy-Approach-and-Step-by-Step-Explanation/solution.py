class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        n = len(adj)
        dist = [-1] * n
        q = deque([u])
        dist[u] = 0

        while q:
            node = q.popleft()

            if node == v:
                return dist[node]

            for nei in adj[node]:
                if dist[nei] == -1:
                    dist[nei] = dist[node] + 1
                    q.append(nei)

        return -1