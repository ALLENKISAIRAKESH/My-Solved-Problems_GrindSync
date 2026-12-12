from collections import deque

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)

        if n <= 2:
            return list(range(n))

        degree = [len(adj[i]) for i in range(n)]
        q = deque()

        # Add all leaf nodes
        for i in range(n):
            if degree[i] == 1:
                q.append(i)

        remaining = n

        # Remove leaves layer by layer
        while remaining > 2:
            size = len(q)
            remaining -= size

            for _ in range(size):
                node = q.popleft()

                for neighbor in adj[node]:
                    degree[neighbor] -= 1

                    if degree[neighbor] == 1:
                        q.append(neighbor)

        return list(q)