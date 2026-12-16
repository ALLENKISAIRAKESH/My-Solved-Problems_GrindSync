class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)
        visited = [False] * n
        start = -1
        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break
        if start == -1:
            return 2
        def dfs(u):
            visited[u] = True

            for v in adj[u]:
                if not visited[v]:
                    dfs(v)
        dfs(start)
        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0
        odd = 0
        for i in range(n):
            if len(adj[i]) % 2 != 0:
                odd += 1
        if odd == 0:
            return 2
        elif odd == 2:
            return 1
        else:
            return 0