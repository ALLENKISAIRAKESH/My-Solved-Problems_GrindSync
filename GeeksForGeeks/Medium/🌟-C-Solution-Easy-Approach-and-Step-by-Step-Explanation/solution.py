import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:

        n = len(adj)

        def dijkstra(start):
            dist = [float('inf')] * (n + 1)
            dist[start] = 0
            pq = [(0, start)]

            while pq:
                d, u = heapq.heappop(pq)

                if d != dist[u]:
                    continue

                for v, w in adj[u - 1]:
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return dist

        dist_src = dijkstra(src)
        dist_dest = dijkstra(dest)

        if dist_src[dest] == float('inf'):
            return [-1]

        shortest = dist_src[dest]
        path = [src]
        u = src

        while u != dest:
            for v, w in sorted(adj[u - 1]):
                if (dist_src[u] + w == dist_src[v] and
                    dist_src[v] + dist_dest[v] == shortest):

                    path.append(v)
                    u = v
                    break

        return path