class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        stack = []
        def dfs(node):
            visited[node] = True
            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)
            stack.append(node)
        def dfs2(node, graph):
            visited[node] = True
            for nei in graph[node]:
                if not visited[nei]:
                    dfs2(nei, graph)
        for i in range(n):
            if not visited[i]:
                dfs(i)
        rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)
        visited = [False] * n
        count = 0
        while stack:
            node = stack.pop()
            if not visited[node]:
                dfs2(node, rev)
                count += 1
        return count