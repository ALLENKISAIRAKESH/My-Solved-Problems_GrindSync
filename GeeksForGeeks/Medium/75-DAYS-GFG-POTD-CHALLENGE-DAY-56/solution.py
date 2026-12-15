class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        n = len(adj)
        visited = [False] * n
        q = deque([(0, 0)])
        visited[0] = True
        while q:
            node, level = q.popleft()
            if node == x:
                return level
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    q.append((neighbor, level + 1))
        return -1