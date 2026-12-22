class DSU:
    def __init__(self, n):
        self.parents = list(range(n))
        self.size = [1] * n

    def find(self, a):
        if self.parents[a] != a:
            self.parents[a] = self.find(self.parents[a])
        
        return self.parents[a]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.size[root_b] > self.size[root_a]:
            root_a, root_b = root_b, root_a

        self.parents[root_b] = root_a
        self.size[root_a] += self.size[root_b]

        return True


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        """
        Approach:
        Disjoint Set Union (DSU) with path compression and union by size.

        Explanation:
        Initially, every node belongs to its own connected component.
        Process each edge and attempt to merge its two endpoints.

        If both endpoints already belong to the same component,
        adding the edge creates a cycle. Therefore, this edge is
        the redundant connection.

        Time Complexity:
        O(E * alpha(V)), effectively O(E).
        Each DSU operation takes nearly constant amortized time.

        Space Complexity:
        O(V) for the parents and size arrays.

        V = number of vertices
        E = number of edges
        """
        n = 0

        for u, v in edges:
            n =  max(n, u, v)

        dsu = DSU(n+1)

        ans = []
        for u, v in edges:
            if not dsu.union(u, v):
                return [u,v]

        
