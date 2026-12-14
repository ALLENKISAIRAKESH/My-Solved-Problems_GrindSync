class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * n
        order = []

        def dfs1(u):
            visited[u] = True
            for v in adj[u]:
                if not visited[v]:
                    dfs1(v)
            order.append(u)

        for i in range(n):
            if not visited[i]:
                dfs1(i)

        comp = [-1] * n
        sizes = []
        cid = 0

        def dfs2(u):
            comp[u] = cid
            sizes[cid] += 1
            for v in rev[u]:
                if comp[v] == -1:
                    dfs2(v)

        for u in reversed(order):
            if comp[u] == -1:
                sizes.append(0)
                dfs2(u)
                cid += 1

        out = [False] * cid

        for u, v in gates:
            u -= 1
            v -= 1
            if comp[u] != comp[v]:
                out[comp[u]] = True

        sinks = [i for i in range(cid) if not out[i]]

        return sizes[sinks[0]] if len(sinks) == 1 else 0