class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        INF = float('inf')
        ans = INF
        edges = []
        for u in range(n):
            for v, w in adj[u]:
                if u < v:
                    edges.append((u, v, w))
        for src, dest, weight in edges:
            dist = [INF] * n
            dist[src] = 0
            pq = [(0, src)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == dest:
                    break
                for v, w in adj[u]:
                    if (u == src and v == dest and w == weight) or \
                       (u == dest and v == src and w == weight):
                        continue
                    new_dist = d + w
                    if new_dist < dist[v]:
                        dist[v] = new_dist
                        heapq.heappush(pq, (new_dist, v))
            if dist[dest] != INF:
                ans = min(ans, weight + dist[dest])
        return ans