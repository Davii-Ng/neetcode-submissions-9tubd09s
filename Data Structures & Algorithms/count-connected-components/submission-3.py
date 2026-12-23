class DSU:
    def __init__(self, n):
        self.parents = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])

        return self.parents[x]

    def union(self, a , b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parents[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        
        return True


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        Approach:
        Disjoint Set Union (DSU) with path compression
        and union by size.

        Explanation:
        Initially, there are n connected components because
        every node is independent.

        Iterate through each edge and attempt to merge the
        components containing its two endpoints.

        If union returns True, two different components
        have been merged, so decrease the component count by 1.

        If union returns False, both nodes already belong to
        the same component, so the count remains unchanged.

        Return the remaining number of connected components.

        Time Complexity:
        O(V + E * alpha(V)), effectively O(V + E).
        - O(V) to initialize the DSU.
        - O(alpha(V)) amortized for each union operation.

        Space Complexity:
        O(V) for the parents and size arrays.

        V = number of vertices
        E = number of edges
        alpha = inverse Ackermann function (nearly constant)
        """

        if not edges: return n      #If there's no edge there will be n distinct nodes

        dsu = DSU(n)
        ans = 1

        parent = []
        visited = set()

        for u, v in edges:
            if dsu.union(u,v):
                n -= 1
        
        return n