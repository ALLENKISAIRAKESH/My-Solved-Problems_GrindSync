class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [0] * n
        def isSafe(node, c):
            for nei in adj[node]:
                if color[nei] == c:
                    return False
            return True
        def solve(node):
            if node == n:
                return True
            for c in range(1, m + 1):
                if isSafe(node, c):
                    color[node] = c
                    if solve(node + 1):
                        return True
                    color[node] = 0
            return False
        return solve(0)