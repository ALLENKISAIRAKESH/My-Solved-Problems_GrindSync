class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        visited = [False] * n
        pq = [(0, 0)]  
        mst_weight = 0
        while pq:
            weight, u = heapq.heappop(pq)
            if visited[u]:
                continue
            visited[u] = True
            mst_weight += weight
            for v, w in adj[u]:
                if not visited[v]:
                    heapq.heappush(pq, (w, v))
        return mst_weight