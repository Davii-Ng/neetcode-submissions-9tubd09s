class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges: 
            return n

        adj = defaultdict(list)

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node, visited):
            if node in visited:
                return
            
            visited.add(node)
            for neighbor in adj[node]:
                if neighbor not in visited:
                    dfs(neighbor, visited)
        
        visited = set()
        ans = 0

        for i in range(n):
            if i not in visited:
                dfs(i, visited)
                ans += 1

        return ans