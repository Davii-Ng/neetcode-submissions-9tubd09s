class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        Approach:
        DFS + Connected Components

        Explanation:
        Construct an undirected graph using an adjacency list.

        Iterate through every node in the graph. Whenever an
        unvisited node is encountered, perform DFS to visit
        all nodes belonging to its connected component.

        Each new DFS traversal represents exactly one new
        connected component.

        Isolated nodes are also counted as individual components.

        Time Complexity:
        O(V + E)
        - O(E) to construct the adjacency list.
        - O(V + E) to traverse the graph.

        Space Complexity:
        O(V + E)
        - O(V + E) for the adjacency list.
        - O(V) for the visited set.
        - O(V) for the recursive call stack.

        V = number of vertices
        E = number of edges
        """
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