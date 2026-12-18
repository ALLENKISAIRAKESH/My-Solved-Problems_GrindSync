import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)

        dist = [float('inf')] * (n + 1)
        parent = list(range(n + 1))

        dist[src] = 0
        pq = [(0, src)]

        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue

            for v, w in adj[u - 1]:
                new_dist = d + w

                if new_dist < dist[v]:
                    dist[v] = new_dist
                    parent[v] = u
                    heapq.heappush(pq, (new_dist, v))

        if dist[dest] == float('inf'):
            return [-1]

        path = []
        node = dest

        while node != src:
            path.append(node)
            node = parent[node]

        path.append(src)
        path.reverse()

        return path