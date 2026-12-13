class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        visited = [False] * n
        ans = -1

        for start in range(n):
            if visited[start]:
                continue

            step_index = {}
            curr = start
            step = 0

            while curr != -1 and not visited[curr]:
                step_index[curr] = step
                step += 1
                nxt = adj[curr][0] if adj[curr] else -1

                if nxt != -1 and nxt in step_index:
                    ans = max(ans, step - step_index[nxt])
                    break

                curr = nxt

            for node in step_index:
                visited[node] = True

        return ans