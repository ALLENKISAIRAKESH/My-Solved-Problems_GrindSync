class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        if len(edges) != V - 1:
            return False
        parent = list(range(V))
        rank = [0] * V
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(u, v):
            pu = find(u)
            pv = find(v)
            if pu == pv:
                return False
            if rank[pu] < rank[pv]:
                pu, pv = pv, pu
            parent[pv] = pu
            if rank[pu] == rank[pv]:
                rank[pu] += 1
            return True
        for u, v in edges:
            if not union(u, v):
                return False
        return True