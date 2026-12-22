class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)



        def dfs(node, target, visited):
            if node == target:
                return True

            visited.add(node)
            
            for neighbor in adj[node]:
                if neighbor not in visited:
                    if dfs(neighbor, target, visited):
                        return True
            
            return False
                

        

        for u,v in edges:
            visited = set()
            if dfs(u, v, visited):
                return [u, v]

            adj[u].append(v)
            adj[v].append(u)
            
