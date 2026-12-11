class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)
        def dfs(start):
            visited = [False] * n
            stack = [(start, 0)]
            visited[start] = True
            farthest = start
            max_dist = 0
            while stack:
                node, dist = stack.pop()
                if dist > max_dist:
                    max_dist = dist
                    farthest = node
                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        stack.append((nei, dist + 1))
            return farthest, max_dist
        node, _ = dfs(0)
        _, ans = dfs(node)
        return ans