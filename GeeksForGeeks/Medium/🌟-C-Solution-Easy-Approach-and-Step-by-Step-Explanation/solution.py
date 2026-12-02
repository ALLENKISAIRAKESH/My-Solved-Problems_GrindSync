class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        color = [-1] * n

        for i in range(n):
            if color[i] == -1:
                queue = [i]
                color[i] = 0

                while queue:
                    node = queue.pop(0)

                    for nei in adj[node]:
                        if color[nei] == -1:
                            color[nei] = 1 - color[node]
                            queue.append(nei)

                        elif color[nei] == color[node]:
                            return False

        return True