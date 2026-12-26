class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n -1: return False

        visited = set()

        adj = defaultdict(list)
            
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node, parent, visited):
            if node in visited:
                return False

            visited.add(node)
            for neighbor in adj[node]:
                if neighbor == parent:
                    continue
                if not dfs(neighbor, node, visited):
                    return False
            
            return True

        visited = set()        
        if not dfs(0, -1, visited):
            return False

        return len(visited) == n