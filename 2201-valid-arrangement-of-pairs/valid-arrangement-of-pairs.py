from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1
        start = pairs[0][0]
        for k, d in deg.items():
            if d == 1:
                start = k
                break
        stack = [start]
        res = []
        while stack:
            a = adj[stack[-1]]
            if a:
                stack.append(a.pop())
            else:
                u = stack.pop()
                if stack:
                    res.append([stack[-1], u])
        res.reverse()
        return res